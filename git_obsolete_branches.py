#!/usr/bin/env python3
# SPDX-License-Identifier: Unlicense
# SPDX-SnippetCopyrightText: Copyright 2026 Falk Werner <github.com/falk-werner>

"""List local-only branches of a Git repository."""

import subprocess
import sys
from typing import List

def run(command: List[str]) -> str:
    """
    Executes a command and returns it's standard output.

    :param List[str] command: command to run
    :return: standard output of command
    :rtype: str
    :raises: if command execution is not successful
    """
    result = subprocess.run(command, check=True, capture_output=True, text=True)
    return result.stdout


def git_list_remotes() -> List[str]:
    """
    List remotes of the Git repository in the current working directory.

    :return: List of the remotes.
    :rtype: List[str]
    :raises: if command exection is not successful
    """
    result = run(['git', 'remote'])
    return result.split()

def git_list_remote_brances() -> List[str]:
    """
    List remote branches of the Git repository in the current working directory.

    :return: List of remote branches.
    :rtype: List[str]
    :raises: if command exection is not successful
    """
    result = run(['git', 'branch', '-r', '--no-color', '-q', '--format=%(refname:short)'])
    return result.split()

def git_list_local_brances() -> List[str]:
    """
    List local branches of the Git repository in the current working directory.

    :return: List of remote branches.
    :rtype: List[str]
    :raises: if command exection is not successful
    """
    result = run(['git', 'branch', '--no-color', '-q', '--format=%(refname:short)'])
    return result.split()

def is_local_only_branch(local_branch: str, remotes: List[str], remote_branches: List[str]) -> bool:
    """
    Returns True if the given branch is local only.

    :param str local_branch: Name of the local branch
    :param List[str] remotes: List of remotes
    :param List[str] remote_branches: List of remote branches
    :return: List of remote branches.
    :rtype: bool
    """
    for remote in remotes:
        branch_name = f"{remote}/{local_branch}"
        if branch_name in remote_branches:
            return False
    return True


def main():
    """
    Lists the local-only branches of the Git repository in the current working directory.

    Prints a list of the names of local-only branches, if there are any.
    Prints nothing, if there aren't any local-only branches.
    Prints an error message and exits with exit code 1, if command execution fails.
    """
    try:
        remotes = git_list_remotes()
        remote_branches = git_list_remote_brances()
        local_branches = git_list_local_brances()
        local_only_branches = []
        for local_branch in local_branches:
            if is_local_only_branch(local_branch, remotes, remote_branches):
                local_only_branches.append(local_branch)
        local_only_branches.sort()
        for branch_name in local_only_branches:
            print(branch_name)
    except Exception as ex:
        print("error: failed to list branches (Is this a git repository? Is git installed?)", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()

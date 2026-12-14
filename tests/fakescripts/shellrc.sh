## \brief Configure the interactive shell.

## \alias ll List all files.
## Include hidden files.
alias ll='ls -la'

## \alias gs Show the working tree status.
alias gs='git status'

## \prompt PS1 Show the current directory.
## End with a dollar sign.
PS1='\w$ '

## \prompt PS2 Mark a continued command.
PS2='> '

## \trap EXIT Remove temporary files.
## Run after successful and failed commands.
trap cleanup EXIT

## \trap INT Stop the current operation.
trap stop_operation INT

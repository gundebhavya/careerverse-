import { ReactNode } from 'react';

interface BadgeProps {
  children: ReactNode;
  variant?: 'blue' | 'purple' | 'cyan' | 'green' | 'orange' | 'red' | 'default';
  className?: string;
}

export function Badge({ children, variant = 'default', className = '' }: BadgeProps) {
  const variantClasses = {
    blue: 'badge-blue',
    purple: 'badge-purple',
    cyan: 'badge-cyan',
    green: 'badge-green',
    orange: 'badge-orange',
    red: 'badge-red',
    default: 'bg-white/10 text-gray-300',
  };

  return (
    <span className={`badge ${variantClasses[variant]} ${className}`}>
      {children}
    </span>
  );
}

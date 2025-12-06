// website/docusaurus.config.ts
import { themes as prismThemes } from 'prism-react-renderer';
import type { Config } from '@docusaurus/types';

const config: Config = {
  title: 'Physical AI and Humanoid Robotics',
  tagline: 'A comprehensive guide to Physical AI and humanoid robots.',
  favicon: 'img/favicon.ico',

  url: 'https://Tabsheera-Shakeel.github.io',
  baseUrl: '/Physical-AI-Humanoid-Robotics-Textbook/',

  organizationName: 'Tabsheera-Shakeel',
  projectName: 'ai-book-hackathon',

  onBrokenLinks: 'ignore',
  onBrokenMarkdownLinks: 'warn',

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          routeBasePath: '/',                    // serves docs at root (/)
          sidebarPath: './sidebars.ts',          // ← CORRECT STRING PATH
        },
        blog: {
          showReadingTime: true,
        },
        theme: {
          customCss: './src/css/custom.css',
        },
      },
    ],
  ],

  themeConfig: {
    colorMode: {
      respectPrefersColorScheme: true,
    },
    navbar: {
      title: 'Physical AI and Humanoid Robotics',
      logo: {
        alt: 'Physical AI and Humanoid Robotics Logo',
        src: 'img/logo.svg',
      },
      items: [
        { to: '/introduction/what-is-physical-ai', label: 'Docs', position: 'left' },
        { to: '/blog', label: 'Updates', position: 'left' },
        {
          href: 'https://github.com/Tabsheera-Shakeel/Physical-AI-Humanoid-Robotics-Textbook.git',
          label: 'Documentation GitHub',
          position: 'right',
        },
        {
          href: 'https://github.com/Tabsheera-Shakeel/Physical-AI-Humanoid-Robotics-Code-Examples.git',
          label: 'Code Examples GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: 'Learn',
          items: [
            { label: 'Introduction', to: '/intro' },
            { label: 'Modules', to: '/module-1-ros2' },
          ],
        },
        {
          title: 'More',
          items: [
            { label: 'Blog / Updates', to: '/blog' },
            { label: 'Documentation GitHub', href: 'https://github.com/Tabsheera-Shakeel/Physical-AI-Humanoid-Robotics-Textbook.git' },
            { label: 'Code Examples GitHub', href: 'https://github.com/Tabsheera-Shakeel/Physical-AI-Humanoid-Robotics-Code-Examples.git' },
          ],
        },
      ],
      copyright: `Copyright © ${new Date().getFullYear()} Physical AI and Humanoid Robotics. Built with Docusaurus.`
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
    },
  },
};

export default config;
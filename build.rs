fn main() {
    if std::env::var("CARGO_CFG_TARGET_OS").as_deref() == Ok("macos") {
        pyo3_build_config::add_extension_module_link_args();
    }
}

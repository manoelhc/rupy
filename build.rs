const TARGET_OS_VAR: &str = "CARGO_CFG_TARGET_OS";

fn main() {
    if std::env::var(TARGET_OS_VAR).as_deref() == Ok("macos") {
        pyo3_build_config::add_extension_module_link_args();
    }
}

"""US5251063A/table-1: three-element infrared lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import DataMaterial
from optiland.mtf import FFTMTF
from optiland.optic import Optic
from optiland.wavefront import OPD

INF = np.inf
WAVELENGTHS = (4.3, 3.4, 5.2)
WEIGHTS = (1.0, 0.5, 0.5)
EPD = 2 * 25.576769
FIELDS = {"0": 0.0, "70": 1.980, "100": 2.828}

ORDER = np.argsort(WAVELENGTHS)
INDICES = {
    "silicon": (3.424332, 3.429186, 3.421818),
    "germanium": (4.0214, 4.034114, 4.014581),
}


def glass(name):
    return DataMaterial.from_samples(
        list(np.array(WAVELENGTHS)[ORDER]), list(np.array(INDICES[name])[ORDER])
    )


ROWS = [  # radius, thickness, material, CC, AD (r^4), AE (r^6)
    (95.775, 5.7, "silicon", -1.260288, -2.10940e-08, -4.82038e-11),
    (362.56, 9.8, None),
    (-115.48, 4.3, "germanium", -12.095072, 2.05607e-07, -3.62017e-11),
    (-296.4, 40.0, None),
    (39.525, 5.0, "silicon", -0.984138, 8.95639e-07, -2.08363e-11),
    (40.973, 41.47915, None),
]


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


lens = Optic("US5251063A/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material, *shape) in enumerate(ROWS, start=1):
    extra = {}
    if shape:
        conic, *terms = shape
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=glass(material) if material else "air",
        is_stop=i == 1,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
for angle in FIELDS.values():
    lens.fields.add(y=angle)
for w, weight in zip(WAVELENGTHS, WEIGHTS):
    lens.wavelengths.add(w, is_primary=w == WAVELENGTHS[0], weight=weight)


def strehl(angle, wavelength):
    """Peak of the point image: tilt is removed, focus is not. Rays on a square grid."""
    field = (0, angle / FIELDS["100"])
    opd = OPD(lens, field, wavelength, distribution="uniform", num_rays=61)
    waves = array(opd.get_data(field, wavelength).opd)
    x, y = array(opd.distribution.x), array(opd.distribution.y)
    terms = np.c_[np.ones_like(x), x, y]
    waves = waves - terms @ np.linalg.lstsq(terms, waves, rcond=None)[0]
    return abs(np.exp(2j * np.pi * waves).mean()) ** 2


def mtf(frequencies):
    """Weighted mean over the wavelengths. On the axis the transfer functions are real."""
    total = np.zeros(len(frequencies))
    for w, weight in zip(WAVELENGTHS, WEIGHTS):
        result = FFTMTF(lens, fields=[(0, 0)], wavelength=w, num_rays=256, grid_size=1024)
        total += weight * np.interp(
            frequencies, array(result.freq_tang[0]), array(result.mtf[0][0])
        )
    return total / sum(WEIGHTS)


focal = value(lens.paraxial.f2())
out = {"f": focal, "fno": focal / EPD}
for label, angle in FIELDS.items():
    for name, w in (("43", 4.3), ("34", 3.4), ("52", 5.2)):
        out[f"strehl_{name}_{label}"] = strehl(angle, w)
for frequency, result in zip((20, 50, 80, 100), mtf((20, 50, 80, 100))):
    out[f"mtf{frequency}"] = result
print(json.dumps(out))

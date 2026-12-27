"""US5251063A/table-3: fast three-element infrared lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import DataMaterial
from optiland.optic import Optic
from optiland.wavefront import OPD

INF = np.inf
WAVELENGTHS = (9.0, 8.0, 12.0)
EPD = 83.33334
FIELDS = {"0": 0.0, "3p5": 3.5, "5": 5.0}

GERMANIUM = DataMaterial.from_samples([8.0, 9.0, 12.0], [4.0056, 4.0042, 4.0019])
ZNSE = DataMaterial.from_samples([8.0, 9.0, 12.0], [2.41726, 2.4122, 2.39296])

ROWS = [  # radius, thickness, material, K
    (70.01694, 7.47307, GERMANIUM, -0.06772),
    (71.50233, 27.0, "air", 0.0),
    (-517.42425, 5.63758, ZNSE, -16.82474),
    (-743.63318, 52.44256, "air", 0.0),
    (85.02567, 6.55532, GERMANIUM, -0.28703),
    (112.7474, 6.74923, "air", 0.0),
    (INF, 50.38182, "air", 0.0),  # stop
]


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


lens = Optic("US5251063A/table-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material, conic) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material,
        conic=conic, is_stop=i == 7,
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
for angle in FIELDS.values():
    lens.fields.add(y=angle)
for w in WAVELENGTHS:
    lens.wavelengths.add(w, is_primary=w == WAVELENGTHS[0])
lens.ray_tracer.set_aiming("robust")  # the stop is behind the lens


def strehl(angle, wavelength):
    """Peak of the point image: tilt is removed, focus is not. Rays on a square grid."""
    field = (0, angle / FIELDS["5"])
    opd = OPD(lens, field, wavelength, distribution="uniform", num_rays=61)
    waves = array(opd.get_data(field, wavelength).opd)
    x, y = array(opd.distribution.x), array(opd.distribution.y)
    terms = np.c_[np.ones_like(x), x, y]
    waves = waves - terms @ np.linalg.lstsq(terms, waves, rcond=None)[0]
    return abs(np.exp(2j * np.pi * waves).mean()) ** 2


focal = value(lens.paraxial.f2())
out = {"f": focal, "fno": focal / EPD}
for label, angle in FIELDS.items():
    for w in WAVELENGTHS:
        out[f"strehl_{w:.0f}_{label}"] = strehl(angle, w)
print(json.dumps(out))

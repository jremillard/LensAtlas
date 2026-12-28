"""US5251063A/table-5: fast three-element infrared lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import DataMaterial
from optiland.optic import Optic
from optiland.wavefront import OPD

INF = np.inf
WAVELENGTHS = (9.0, 8.0, 12.0)
EPD = 66.16614
FIELDS = {"0": 0.0, "3p5": 3.5, "5": 5.0}

GERMANIUM = DataMaterial.from_samples([8.0, 9.0, 12.0], [4.0056, 4.0042, 4.0019])
ZNS = DataMaterial.from_samples([8.0, 9.0, 12.0], [2.2228, 2.2123, 2.17])

ROWS = [  # radius, thickness, material, K
    (66.70624, 7.47378, GERMANIUM, -0.06888),
    (68.69355, 15.0, "air", 0.0),
    (-2421.54311, 5.63812, ZNS, -489.14951),
    (-4863.26768, 52.44758, "air", 0.0),
    (101.51108, 6.55595, GERMANIUM, -0.78014),
    (137.03175, 54.38703, "air", 0.0),  # stop
]


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


lens = Optic("US5251063A/table-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material, conic) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material,
        conic=conic, is_stop=i == 6,
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
for angle in FIELDS.values():
    lens.fields.add(y=angle)
for w in WAVELENGTHS:
    lens.wavelengths.add(w, is_primary=w == WAVELENGTHS[0])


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

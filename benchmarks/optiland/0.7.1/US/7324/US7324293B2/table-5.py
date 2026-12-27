"""US7324293B2/table-5: camera lens, 9 elements, 21.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.02, 1.9, (1.66672, 48.3)),  # 1: stop
    (393.172, 0.1, None),
    (18.258, 0.15, (1.52972, 42.7)),
    (16.938, 1.1, (1.804, 46.6)),
    (7.65, 4.23, None),  # 5
    (25.571, 1.2, (1.7725, 49.6)),
    (10.183, 1.42, None),
    (14.055, 3.28, (1.80518, 25.4)),
    (1551.792, 4.93, None),
    (-6615.794, 2.32, (1.53172, 48.9)),  # 10
    (-17.53, 1.5, (1.80518, 25.4)),
    (43.071, 0.53, None),
    (-255.095, 2.97, (1.497, 81.6)),
    (-11.269, 0.1, None),
    (-91.438, 2.08, (1.6968, 55.5)),  # 15
    (-19.36, 38.516837, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 3.1989e-05, -3.2959e-08, 1.162e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7324293B2/table-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

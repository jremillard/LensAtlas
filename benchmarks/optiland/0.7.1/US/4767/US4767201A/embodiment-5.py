"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    5: (0.0, -0.000959778, 0.0, -5.64421e-06, 1.47998e-08, 5.45863e-10, 6.8777e-12, 6.77105e-14, 5.88262e-16, 4.69128e-18),
    8: (0.0, 0.00242989, 0.0, -3.87979e-06, 8.02987e-07, -3.21202e-08, -2.051e-10, 6.81212e-12, 9.15937e-13, 1.73678e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.512, 9.33, 1.6228),  # 1
    (69.61, 3.33, None),
    (-101.022, 2.67, 1.84666),
    (48.977, 3.0, None),
    (57.321, 5.67, 1.5927),  # 5
    (-47.562, 18.91, None),
    (-15.594, 3.33, 1.6968),
    (-19.7, 46.46, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

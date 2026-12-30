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
    5: (0.0, -0.000721411, 0.0, -6.09173e-06, 1.72427e-08, 6.12968e-10, 7.88608e-12, 8.14185e-14, 7.64055e-16, 6.8336e-18),
    7: (0.0, -0.00256164, 0.0, -1.71989e-06, -6.88711e-08, -7.55129e-10, -6.79709e-12, -6.3249e-14, -7.1773e-16, -1.2475e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.529, 9.33, 1.6228),  # 1
    (66.399, 3.33, None),
    (-96.597, 2.67, 1.84666),
    (49.246, 3.0, None),
    (55.134, 5.67, 1.5927),  # 5
    (-46.736, 19.48, None),
    (-16.149, 3.33, 1.6968),
    (-20.838, 45.91, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-6")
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

"""Endoscope objective with two magnifications, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d19
    1: (1.53, 0.289, 0.0372395),
    2: (0.382, 1.423, 0.07104348),
}


def rows(d7, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.3053, 1.883),  # 1
        (1.1448, 0.5953, None),
        (INF, 2.8619, 1.8061),
        (INF, 0.4198, None),
        (-2.0996, 0.1908, 1.69895),  # 5
        (INF, 0.7632, 1.51633),
        (-1.8687, d7, None),
        (3.6692, 1.9079, 1.755),
        (-2.8708, 0.6105, None),
        (-1.7515, 0.3053, 1.69895),  # 10
        (-5.0808, 0.1908, None),
        (8.6695, 0.9158, 1.72916),
        (-53.644, 0.0763, None),
        (INF, d14, None),
        (INF, 0.4732, 1.514),  # 15
        (INF, 1.5263, None),
        (INF, 0.6105, 1.51633),
        (INF, 0.6105, 1.52),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943959B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))

"""US8498057B2/embodiment-7: zoom lens, 6 elements, 4.7 to 22.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12, d16; F/4 is assumed, no result depends on it
    1: (4.7, 4.0, 16.66, 2.859, 3.75, 0.589218),
    2: (10.0, 4.0, 6.128, 10.219, 2.676, 0.58693),
    3: (22.2, 4.0, 0.418, 23.391, 1.8, 0.582484),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.174e-04, 5.039e-07, 2.271e-07, -6.072e-09),
    4: (0.0, -3.576e-04, -4.429e-06, 3.568e-07, -1.108e-08),
    9: (3.129, -1.283e-03, -1.059e-04, -3.405e-07, -5.529e-07),
    10: (-0.021, 1.161e-03, 2.788e-05, -7.9e-06, 3.064e-07),
    11: (0.0, 5.854e-04, -3.847e-05, 3.002e-06, -7.604e-08),
    12: (0.0, 1.064e-03, -6.464e-05, 4.366e-06, -1.052e-07),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-135.883, 0.7, (1.72916, 54.7)),  # 1
        (6.777, 2.025, None),
        (16.29, 1.93, (1.6355, 23.9)),
        (91.631, d4, None),
        (INF, 0.65, None),  # 5: stop
        (6.486, 2.28, (1.883, 40.8)),
        (-19.667, 0.74, (2.00272, 19.3)),
        (53.847, 0.679, None),
        (7.624, 1.0, (1.6355, 23.9)),
        (4.575, d10, None),  # 10
        (51.619, 1.83, (1.54358, 55.7)),
        (-12.118, d12, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8498057B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

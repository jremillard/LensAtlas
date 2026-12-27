"""US6987623B2/example-2: zoom lens, 7 elements, 15.995 to 10.894 mm, f/3.57 to 3.58. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d8, d13
    1: (15.995, 3.57, 2.0, 50.281624),
    2: (10.894, 3.58, 14.083, 38.19887),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.2117e-05, -1.5061e-15, -1.84e-20, -2.3291e-25),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (68.0, 1.5, 1.804),  # 1
        (16.5574, 11.5166, None),
        (-2260.8901, 1.5, 1.804),
        (30.2068, 9.0698, None),
        (25.3773, 11.0, 1.5927),  # 5
        (-19.4665, 11.0, 1.7432),
        (58.8171, 11.0513, None),
        (INF, d8, None),  # 8: stop
        (26.6193, 9.4624, 1.497),
        (-31.9272, 8.5344, None),  # 10
        (-52.2854, 11.0, 1.497),
        (-14.2167, 1.5, 1.84666),
        (-21.7709, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US6987623B2/example-2")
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
            material=IdealMaterial(glass) if glass else "air",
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

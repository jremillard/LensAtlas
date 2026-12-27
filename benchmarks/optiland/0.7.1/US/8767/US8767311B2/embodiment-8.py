"""US8767311B2/embodiment-8: zoom lens, 7 elements, 3.95 to 10.86 mm, f/2.89 to 6.02. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d14, d16, d18
    1: (3.95, 2.89, 38.49, 6.18, 0.5, 1.63, 0.13),
    2: (6.6, 4.29, None, 3.59, 2.33, 0.75, 1.76),
    3: (10.86, 6.02, None, 0.45, 3.88, 0.46, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -3.33095e-04, 1.19653e-05, 0.0),
    3: (0.0, -1.05386e-03, 3.9591e-06, -1.50081e-06),
    8: (0.0, 3.02633e-03, 2.68826e-04, 1.02771e-04),
    9: (0.0, 9.09002e-03, 6.83074e-04, 2.06543e-04),
    15: (0.0, -6.19167e-03, 1.33195e-04, -2.07936e-04),
    16: (0.0, 1e-03, -5.21145e-04, -4.85216e-05),
    17: (0.0, 7.04979e-03, -9.32933e-04, 1.7033e-05),
    18: (0.0, -2.52136e-05, -4.06686e-04, 0.0),
}  # fmt: skip


def rows(d7, d14, d16, d18):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.0, None),  # 1
        (15.585, 0.7, (1.864, 40.58)),
        (4.443, 1.55, None),
        (INF, 5.9, (1.883, 40.76)),
        (INF, 0.1, None),  # 5
        (7.056, 0.77, (2.0027, 19.32)),
        (8.202, d7, None),
        (3.647, 1.27, (1.497, 81.54)),
        (13.889, 0.15, None),
        (INF, 0.15, None),  # 10: stop
        (24.353, 2.0, (1.497, 81.54)),
        (-5.948, 0.1, None),
        (35.719, 2.0, (1.76182, 26.52)),
        (5.339, d14, None),
        (13.282, 2.0, (1.497, 81.54)),  # 15
        (-3.692, d16, None),
        (-3.474, 0.5, (1.6779, 55.34)),
        (34.692, d18, None),
        (INF, 0.5, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8767311B2/embodiment-8")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

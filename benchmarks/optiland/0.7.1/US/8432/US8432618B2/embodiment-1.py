"""US8432618B2/embodiment-1: zoom lens, 11 elements, 4.751 to 82.62 mm, f/2.92 to 4.26. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.751, 2.92486, 38.5676, 0.6, 27.7961, 5.4844, 6.5511, 0.895826),
    2: (30.0025, 3.57246, None, 23.5768, 5.1165, 6.8655, 12.7118, 0.869748),
    3: (82.6202, 4.25648, None, 31.3391, 2.1, 18.4089, 4.6022, 0.843172),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.19861e-07, 1.19643e-06, -1.99492e-08, 9.22946e-11),
    7: (0.0, -2.80307e-05, -2.5061e-06, 2.50202e-07, -5.28542e-09),
    15: (0.0, -4.71331e-04, -5.18201e-06, -8.11898e-07, 1.27773e-08),
    18: (0.0, -1.57275e-05, 1.25521e-06, -1.76417e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (57.95131, 1.15, (1.84666, 23.8)),  # 1
        (35.22252, 5.331, (1.497, 81.6)),
        (-329.0392, 0.15, None),
        (30.25473, 3.4, (1.72916, 54.7)),
        (74.29786, d5, None),  # 5
        (86.76676, 1.4, (1.8047, 41)),
        (7.17138, 4.153, None),
        (-28.12858, 0.8, (1.7725, 49.6)),
        (14.932, 0.8017, None),
        (15.09606, 2.1, (1.92286, 20.9)),  # 10
        (448.3589, d11, None),
        (INF, 1.2, None),  # 12: stop
        (6.83784, 2.0, (1.497, 81.6)),
        (92.77361, 2.6, None),
        (12.04701, 1.7, (1.74993, 45.4)),  # 15
        (-11.68449, 0.45, (1.8061, 33.3)),
        (8.69889, d17, None),
        (15.03761, 2.9, (1.60602, 57.4)),
        (-11.34538, 0.55, (1.68893, 31.2)),
        (-43.3535, d20, None),  # 20
        (INF, 0.9, (1.51633, 64)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8432618B2/embodiment-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

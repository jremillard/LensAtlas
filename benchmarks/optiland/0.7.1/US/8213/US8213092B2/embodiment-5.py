"""US8213092B2/embodiment-5: zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.24 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16, d18
    1: (4.63, 2.24, 35.48, 30.33, 1.28, 4.09, 3.55),
    2: (18.8, 4.34, 11.65, 4.83, 7.75, 12.29, 5.1),
    3: (34.8, 7.0, 6.35, 1.74, 11.1, 27.74, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (202.548, 3.42716e-05, -3.35143e-07, 4.20559e-09, -9.5527e-12),
    2: (-1.47758, 3.24817e-04, -6.25951e-07, 7.04855e-09, 1.0212e-10),
    6: (0.224452, -7.39348e-05, -5.04601e-07, 2.72153e-08, 3.30535e-09),
    7: (-106.849, 5.38265e-05, 3.80638e-07, 1.10839e-07, 3.07414e-09),
}  # fmt: skip


def rows(d4, d13, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-153.671, 1.3, (1.84862, 40)),  # 1
        (7.346, 2.71, None),
        (12.755, 2.0, (1.94595, 18)),
        (24.318, d4, None),
        (INF, -0.6, None),  # 5: stop
        (9.266, 2.5, (1.76414, 49)),
        (173.548, 0.38, None),
        (8.427, 2.0, (1.804, 46.6)),
        (-27.461, 0.6, (2.0033, 28.3)),
        (5.951, 1.3, None),  # 10
        (31.778, 1.5, (1.744, 44.8)),
        (-24.032, 0.0, None),
        (INF, d13, None),
        (-12.016, 0.65, (1.70154, 41.2)),
        (-14.329, -0.25, None),  # 15
        (INF, d16, None),
        (30.345, 1.65, (1.60311, 60.6)),
        (-64.644, d18, None),
        (INF, 1.3, (1.51633, 64.1)),
        (INF, 0.64, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8213092B2/embodiment-5")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

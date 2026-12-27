"""US9182575B2/embodiment-8: zoom lens, 7 elements, 4.27 to 20.486 mm, f/2.45 to 6.21. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.27, 2.44803, 41.6796, 12.3267, 2.0724, 4.1921, 1.033598),
    2: (10.4414, 3.71028, None, 2.5746, 7.8501, 5.6399, 1.040405),
    3: (20.4858, 6.2065, None, 0.15, 23.0014, 1.49, 1.029147),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.22751e-04, -5.57619e-06, 5.24555e-08, 7.84525e-10, 2.86538e-11, 3.52576e-13, -2.47398e-14),
    2: (-1.47289, 1.49495e-03, 1.6346e-06, 2.30658e-07, 3.22245e-09, 1.59094e-11, 4.57897e-12, 9.80534e-13),
    5: (-0.391335, -1.31856e-04, 1.04723e-05, -2.19704e-07, -1.31946e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (43.35, 0.1, (1.883, 40.8)),  # 1
        (4.634, 1.801, None),
        (7.028, 0.892, (1.92287, 18.9)),
        (11.213, d4, None),
        (4.233, 2.0, (1.7725, 49.6)),  # 5
        (9.101, 0.5, (1.64769, 33.8)),
        (3.65, 0.48, None),
        (8.196, 0.5, (1.76183, 26.5)),
        (4.031, 2.0, (1.60311, 60.6)),
        (-11.565, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (35.71, 0.535, (1.60311, 60.6)),
        (-38.289, d13, None),
        (INF, 1.4, (1.51633, 64.1)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9182575B2/embodiment-8")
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

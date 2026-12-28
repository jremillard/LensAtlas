"""US8670184B2/table-1: zoom lens, 5 elements, 4.18 to 25.32 mm, f/3.5 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d15
    1: (4.18, 3.5, 43.2, 19.588, 3.081, 3.409, 0.591386),
    2: (10.48, 5.6, 20.3, 6.049, 10.841, 3.374, 0.593575),
    3: (25.32, 6.6, 8.6, 0.741, 29.02, 3.439, 0.600573),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.554e-04, -1.434e-05, 7.861e-08, 0.0),
    2: (0.0, -1.314e-04, 4.08e-05, -9.891e-07, 1.228e-09),
    3: (0.0, -1.024e-03, 2.519e-05, -6.169e-07, 1.172e-08),
    4: (0.0, -5.198e-04, 1.388e-06, -1.124e-07, 3.584e-09),
    6: (-3.526, 2.131e-03, -2.085e-05, -3.156e-06, 0.0),
    7: (0.0, 2.356e-03, -1.909e-04, 4.201e-06, 0.0),
    8: (0.0, 5.387e-05, -2.597e-05, -1.342e-05, 9.144e-07),
    9: (0.0, -3.227e-03, 4.794e-04, -9.257e-05, 5.208e-06),
    10: (0.0, 6.914e-04, -3.22e-05, 1.737e-06, -2.837e-08),
    11: (0.0, 1.081e-03, -5.843e-05, 2.968e-06, -5.178e-08),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-27.097, 0.65, (1.76802, 49.2)),  # 1
        (6.747, 1.987, None),
        (9.309, 2.188, (1.63548, 23.9)),
        (29.934, d4, None),
        (INF, 0.55, None),  # 5: stop
        (5.35, 2.432, (1.4971, 81.6)),
        (-9.889, 0.05, None),
        (8.343, 2.137, (1.63548, 23.9)),
        (3.457, d9, None),
        (31.761, 1.9, (1.54358, 55.7)),  # 10
        (-17.471, d11, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8670184B2/table-1")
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

"""US8582212B2/example-2-1: zoom lens, 8 elements, 14.285 to 41.09 mm, f/3.64 to 5.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15
    1: (14.285, 3.64, 40.84, 28.665, 2.0, 6.796),
    2: (24.237, 4.5, None, 11.68, 4.542, 13.962),
    3: (41.09, 5.8, None, 3.233, 5.021, 33.612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-351.3695, 5.6281e-05, -1.5969e-07, 1.6724e-09, -1.7698e-11),
    4: (6.5165, 1.393e-05, -2.5816e-07, 2.5151e-11, -2.2224e-11),
    8: (0.0, -5.3759e-05, -6.4826e-07, 1.4027e-08, -4.0383e-10),
    9: (0.0, 4.2907e-05, -5.0492e-07, 7.7123e-09, -3.2023e-10),
    14: (539.3619, 9.0888e-06, -1.3901e-07, 4.0463e-08, -5.3585e-10),
    15: (-6.907, 7.6097e-05, -2.7093e-07, 3.8636e-08, -5.2598e-10),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (66.221, 1.8, (1.7725, 49.6)),  # 1
        (12.156, 4.833, None),
        (596.814, 2.0, (1.52542, 55.78)),
        (38.298, 1.66, None),
        (22.269, 2.24, (1.84666, 23.78)),  # 5
        (44.102, d6, None),
        (INF, 1.0, None),  # 7: stop
        (17.075, 3.623, (1.58313, 59.46)),
        (-36.072, 2.69, None),
        (69.903, 1.194, (1.80518, 25.42)),  # 10
        (18.154, 1.204, None),
        (INF, 3.197, (1.497, 81.54)),
        (-13.7, d13, None),
        (-2946.455, 1.779, (1.52542, 55.78)),
        (25.052, d15, None),  # 15
        (-115.378, 3.32, (1.48749, 70.23)),
        (-35.511, 15.907, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8582212B2/example-2-1")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US8446520B2/embodiment-4: zoom lens, 8 elements, 5.271 to 12.369 mm, f/2.07 to 2.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d7, d13, d15, d17
    1: (5.271, 2.07093, 41.6744, 20.6756, 4.5413, 4.3151, 3.9262, 0.885868),
    2: (8.0458, 2.41762, None, 9.1296, 4.0383, 5.9535, 5.2407, 0.882548),
    3: (12.3688, 2.90325, None, 1.5, 3.0, 7.9915, 7.8248, 0.870725),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.81575, 4.07e-04, -1.69323e-06, 1.55354e-08, -6.73938e-11, 0.0),
    5: (2.34407, -2.77129e-04, -8.78661e-06, 1.99478e-07, -1.20026e-08, 0.0),
    9: (0.0552606, -2.18084e-04, 5.79842e-06, -5.60474e-07, 1.65403e-08, 0.0),
    15: (0.0, 5.1597e-05, 9.83168e-06, -1.34794e-06, 7.28423e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (180.0, 1.85, (1.68966, 53)),  # 1
        (7.084, 4.513, None),
        (13.824, 2.2, (1.92286, 20.9)),
        (19.672, d4, None),
        (10.578, 1.978, (1.8047, 41)),  # 5
        (100.0, 0.5, (1.7552, 27.5)),
        (12.659, d7, None),
        (INF, 0.3, None),  # 8: stop
        (10.495, 2.484, (1.68863, 52.8)),
        (-61.255, 0.654, None),  # 10
        (11.539, 1.461, (1.835, 43)),
        (-24.348, 0.4, (1.72825, 28.3)),
        (6.093, d13, None),
        (13.018, 2.25, (1.60602, 57.4)),
        (120.996, d15, None),  # 15
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446520B2/embodiment-4")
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

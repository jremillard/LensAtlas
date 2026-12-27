"""US10816781B2/table-2: zoom lens, 16 elements, 4.43 to 346.505 mm, f/2.88 to 6.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d23, d26, d29, d31
    1: (4.43, 2.87575, 0.75, 60.13384, 3.49384, 8.5, 4.75515, 1.300162),
    2: (39.218, 4.65096, 64.61154, 18.41985, 17.8741, 13.25234, 2.00614, 1.300483),
    3: (346.505, 6.47791, 96.27731, 1.80999, 20.68068, 24.96239, 0.4, 1.299725),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -2.3567e-05, -8.3836e-07, 2.3372e-08, 0.0),
    18: (0.0, 5.9006e-05, -9.6651e-07, 3.288e-08, -7.9949e-11),
    27: (0.0, -5.644e-05, -8.8494e-07, 1.2292e-08, 0.0),
}  # fmt: skip


def rows(d7, d15, d23, d26, d29, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (484.4033, 2.3, (1.7859, 44.1699)),  # 1
        (85.0, 7.3809, (1.437001, 95.1004)),
        (-350.5228, 0.1, None),
        (86.0152, 6.2, (1.49782, 82.5713)),
        (6404.7076, 0.1, None),  # 5
        (94.9006, 5.0, (1.49782, 82.5713)),
        (317.0879, d7, None),
        (285.0282, 1.0, (1.83481, 42.7334)),
        (13.414, 6.1209, None),
        (-28.9721, 0.8, (1.83481, 42.7334)),  # 10
        (65.6936, 0.5807, None),
        (26.2967, 2.8915, (1.92286, 20.8804)),
        (-49.9285, 0.91, None),
        (-23.5354, 0.7, (1.6968, 55.5204)),
        (67.7824, d15, None),  # 15
        (INF, 0.75, None),  # 16: stop
        (12.7205, 3.0, (1.553319, 71.6846)),
        (-64.8335, 2.65, None),
        (27.1737, 1.0, (1.903658, 31.315)),
        (13.1901, 3.0, None),  # 20
        (18.1149, 0.5, (1.7859, 44.1699)),
        (11.11, 3.5, (1.49782, 82.5713)),
        (-30.9288, d23, None),
        (81.6464, 2.3146, (1.53172, 48.7796)),
        (-53.0701, 0.5, (1.49782, 82.5713)),  # 25
        (17.0991, d26, None),
        (23.85, 1.9271, (1.58913, 61.15)),
        (-24.7549, 0.5, (1.71736, 29.5729)),
        (-65.0, d29, None),
        (INF, 0.71, (1.5168, 63.8807)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10816781B2/table-2")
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

"""US7599123B2/example-4: zoom lens, 12 elements, 18.54 to 53.4 mm, f/3.62 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d7, d12, d16, d21
    1: (18.54, 3.62, 29.667, 3.387, 12.84, 38.94565),
    2: (34.98, 3.62, 8.795, 9.401, 6.825, 51.591753),
    3: (53.4, 5.78, 1.972, 13.975, 2.251, 66.284585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.6242e-05, 3.2405e-08, -3.883e-11, 2.2801e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (126.484, 1.9, (1.5168, 64.12)),  # 1
        (16.6, 0.15, (1.55389, 38.09)),
        (14.825, 10.1, None),
        (-112.632, 1.3, (1.5168, 64.12)),
        (33.442, 1.2, None),  # 5
        (30.217, 2.9, (1.71736, 29.52)),
        (78.165, d7, None),
        (35.638, 1.0, (1.7552, 27.51)),
        (17.633, 4.1, (1.5168, 64.12)),
        (-45.157, 0.1, None),  # 10
        (21.687, 2.2, (1.5168, 64.12)),
        (82.472, d12, None),
        (INF, 1.8, None),  # 13: stop
        (-39.396, 2.1, (1.78472, 25.68)),
        (-13.917, 1.0, (1.71999, 50.24)),  # 15
        (45.536, d16, None),
        (-104.847, 2.8, (1.5168, 64.12)),
        (-20.902, 0.1, None),
        (71.133, 5.4, (1.5168, 64.12)),
        (-15.27, 1.0, (1.72825, 28.46)),  # 20
        (-51.354, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7599123B2/example-4")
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

"""US7911708B2/example-5: zoom lens, 10 elements, 5.2 to 29.75 mm, f/3.1 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20
    1: (5.2, 3.1, 0.7281, 8.17997, 2.87007, 3.1377),
    2: (15.0, 4.5, 12.20929, 2.36105, 1.52418, 10.14586),
    3: (29.75, 5.9, 21.07791, 1.11642, 9.47367, 9.82036),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (13.5658, 2.5283e-04, -2.7878e-06, 0.0, 0.0),
    9: (-100.0, 9.908e-04, 5.5015e-05, -5.4492e-06, 2.5552e-07),
    11: (-0.4153, 6.8233e-05, 1.6396e-05, 0.0, 0.0),
    15: (-100.0, 2.6235e-04, 1.6656e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (20.9332, 0.8, (1.90366, 31.31)),  # 1
        (15.6096, 3.4, (1.603, 65.47)),
        (132.9284, d3, None),
        (21.5411, 0.7, (1.85135, 40.1)),
        (4.8, 3.0, None),  # 5
        (-6.6897, 0.6, (1.755, 52.29)),
        (17.5831, 0.3, None),
        (7.1922, 1.4, (1.82114, 24.06)),
        (148.9436, d9, None),
        (INF, 0.3, None),  # 10: stop
        (5.2502, 1.5, (1.76802, 49.23)),
        (12.4615, 0.1, None),
        (6.7844, 0.8, (2.00069, 25.46)),
        (3.2207, 2.9, (1.6172, 54)),
        (-20.3248, 0.3, None),  # 15
        (INF, 0.7, None),
        (13.8399, 0.6, (1.883, 40.77)),
        (6.8992, d18, None),
        (11.2782, 1.1, (1.5168, 64.12)),
        (35.2359, d20, None),  # 20
        (INF, 0.8, (1.5168, 64.12)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.12)),
        (INF, 0.702422, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7911708B2/example-5")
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

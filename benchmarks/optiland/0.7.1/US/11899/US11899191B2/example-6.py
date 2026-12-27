"""US11899191B2/example-6: zoom lens, 22 elements, 45 to 129.6 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, d14, d21, d23, d26
    1: (45.0, 2.25, 1.0, 24.97, 14.15, 19.4),
    2: (103.95, 2.24, 43.38, 4.24, 7.48, 4.43),
    3: (129.6, 2.25, 51.17, 4.86, 1.99, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -2.31283e-08, 3.95673e-12, -1.09447e-15),
    26: (0.0, 1.21365e-06, -2.16657e-11, -2.45189e-13),
}  # fmt: skip


def rows(d14, d21, d23, d26):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (4029.834, 5.15, (1.51633, 64.1)),  # 1
        (-385.01, 0.2, None),
        (1020.499, 3.0, (1.6516, 58.5)),
        (128.034, 30.08, None),
        (-132.222, 2.4, (1.6134, 44.3)),  # 5
        (101.91, 5.59, (1.84666, 23.8)),
        (240.074, 2.45, None),
        (430.739, 6.94, (1.60311, 60.6)),
        (-170.604, 0.3, None),
        (167.508, 2.5, (1.84666, 23.8)),  # 10
        (82.157, 13.08, (1.43875, 94.9)),
        (-155.312, 0.2, None),
        (76.756, 8.95, (1.703, 52.4)),
        (547.699, d14, None),
        (148.74, 1.5, (1.59522, 67.7)),  # 15
        (32.787, 8.13, None),
        (-163.643, 1.5, (1.57099, 50.8)),
        (37.352, 5.54, (2.001, 29.1)),
        (218.366, 3.37, None),
        (-79.877, 1.5, (1.90525, 35)),  # 20
        (-402.317, d21, None),
        (-66.39, 1.5, (1.59522, 67.7)),
        (398.462, d23, None),
        (INF, 1.31, None),  # 24: stop
        (86.32, 4.97, (1.883, 40.8)),  # 25
        (-205.716, d26, None),
        (50.692, 10.51, (1.5941, 60.5)),
        (-53.238, 1.5, (1.77047, 29.7)),
        (48.329, 9.44, None),
        (64.623, 6.2, (2.0509, 26.9)),  # 30
        (-217.688, 0.2, None),
        (65.531, 1.1, (1.85478, 24.8)),
        (28.153, 10.56, (1.43875, 94.7)),
        (-214.93, 0.2, None),
        (97.225, 5.81, (1.89286, 20.4)),  # 35
        (-109.967, 1.1, (1.95375, 32.3)),
        (34.58, 3.65, None),
        (37.676, 6.98, (1.51633, 64.1)),
        (744.601, 62.06, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11899191B2/example-6")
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

"""US12809137B2/example-1: zoom lens, 9 elements, 14.65 to 26.38 mm, f/5.15 to 6.59. Optiland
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

POSITIONS = {  # focal length, F-number, d9, d16, d18
    1: (14.65, 5.15, 23.87, 8.81, 20.66),
    2: (20.72, 5.97, 10.7, 12.75, 23.74),
    3: (26.38, 6.59, 2.52, 12.76, 29.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.0349758e-05, -8.4465208e-08, 3.3396531e-09, -2.2208075e-11),
    6: (0.0, -8.5452165e-05, 3.7294703e-06, -2.6378718e-08, 6.3253528e-11),
    7: (0.0, -6.020806e-05, 3.6012803e-06, -2.492283e-08, 4.9413143e-11),
    17: (0.0, -2.1555952e-04, 1.3739246e-06, -2.056414e-07, 6.9480074e-10),
    18: (0.0, -5.6523145e-05, 4.8666335e-07, -6.9913046e-08, -1.6107487e-11),
}  # fmt: skip


def rows(d9, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (225.6446, 3.0, (1.48749, 70.24)),  # 1
        (-204.712, 0.05, None),
        (156.7462, 1.0001, (1.755, 52.32)),
        (13.1971, 0.1, (1.51876, 54.04)),
        (12.4255, 6.1714, None),  # 5
        (-88.0876, 0.6231, (1.53409, 55.87)),
        (97.9671, 3.2678, None),
        (26.5916, 2.5, (1.80518, 25.42)),
        (78.8988, d9, None),
        (34.2076, 2.5, (1.755, 52.32)),  # 10
        (-43.7324, 2.3426, None),
        (INF, 0.05, None),  # 12: stop
        (16.4283, 1.5639, (1.43875, 94.66)),
        (-52.2578, 1.8051, None),
        (-32.2346, 0.4954, (1.84666, 23.78)),  # 15
        (37.4243, d16, None),
        (-16.5693, 2.6591, (1.53409, 55.87)),
        (-11.1108, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-1")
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

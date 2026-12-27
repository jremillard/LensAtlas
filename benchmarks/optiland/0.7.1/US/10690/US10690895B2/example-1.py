"""US10690895B2/example-1: zoom lens, 15 elements, 12.372 to 98.005 mm, f/4.06 to 4.07. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d23, d26
    1: (12.372, 4.061, 0.5, 19.8, 2.0, 4.426, 18.362),
    2: (35.588, 4.074, 19.263, 5.761, 16.819, 8.505, 16.649),
    3: (98.005, 4.072, 43.611, 1.0, 17.988, 24.183, 15.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.5684e-05, -7.3312e-08, 0.0, 0.0),
    7: (0.0, 2.3193e-05, 3.9017e-07, -9.5112e-10, 5.4619e-11),
    11: (0.0, 4.3153e-05, 2.521e-07, -8.9826e-10, -3.489e-12),
    12: (0.0, 1.2446e-05, 4.8207e-08, -1.2565e-09, 0.0),
    14: (0.0, -3.1521e-05, 4.0187e-08, -5.9613e-10, 7.2686e-13),
    15: (0.0, 5.3e-05, -8.269e-08, 2.4317e-11, 0.0),
    20: (0.0, -6.9843e-06, 5.9426e-08, 0.0, 0.0),
    23: (0.0, 6.3774e-06, -3.564e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d23, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (83.33, 1.7, (1.85478, 24.8)),  # 1
        (57.192, 6.236, (1.497, 81.61)),
        (-2638.825, 0.15, None),
        (55.676, 4.801, (1.497, 81.61)),
        (280.127, d5, None),  # 5
        (-214.906, 1.8, (1.7432, 49.34)),
        (12.623, 6.7, None),
        (-26.244, 1.2, (1.497, 81.61)),
        (62.822, 2.813, (1.85478, 24.8)),
        (-27.095, 1.448, None),  # 10
        (-15.473, 1.2, (1.7432, 49.34)),
        (-55.735, d12, None),
        (INF, 1.5, None),  # 13: stop
        (16.974, 5.852, (1.58313, 59.38)),
        (-76.148, 1.136, None),  # 15
        (-475.191, 2.3, (1.6393, 44.87)),
        (-32.066, 0.3, None),
        (132.65, 1.0, (1.90366, 31.32)),
        (13.751, 5.825, (1.497, 81.61)),
        (-27.166, d20, None),  # 20
        (125.473, 1.869, (1.80518, 25.42)),
        (-117.052, 1.0, (1.58313, 59.38)),
        (22.259, d23, None),
        (127.365, 6.51, (1.497, 81.61)),
        (-19.078, 1.3, (1.85478, 24.8)),  # 25
        (-26.03, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10690895B2/example-1")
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

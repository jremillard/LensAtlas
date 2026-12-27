"""US12535664B2/example-5: zoom lens, 21 elements, 15.45 to 58.2 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d8, d16, d25, d30, d35
    1: (15.45, 2.9, 0.8, 28.06, 14.4, 2.47, 2.46),
    2: (29.99, 2.9, 12.6, 16.26, 3.69, 1.67, 13.97),
    3: (58.2, 2.9, 26.36, 2.5, 0.79, 6.03, 12.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 2.8942e-06, -1.34568e-08, 6.36985e-11, 0.0),
    28: (0.0, -2.64372e-05, -4.41245e-08, -1.20269e-10, 0.0),
    33: (0.0, 9.94261e-06, 5.3436e-08, 4.64696e-10, -1.17368e-12),
}  # fmt: skip


def rows(d8, d16, d25, d30, d35):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (-389.691, 1.4, (1.90366, 31.3)),  # 1
        (82.287, 1.23, None),
        (110.994, 6.05, (1.6516, 58.5)),
        (-281.308, 0.15, None),
        (85.673, 4.31, (1.6516, 58.5)),  # 5
        (806.235, 0.15, None),
        (54.903, 5.58, (1.6516, 58.5)),
        (785.992, d8, None),
        (276.074, 0.9, (1.883, 40.8)),
        (20.141, 4.07, None),  # 10
        (-100.883, 0.8, (1.53775, 74.7)),
        (49.869, 3.05, None),
        (-28.69, 0.8, (1.497, 81.5)),
        (73.099, 3.05, None),
        (69.513, 2.56, (1.7888, 28.4)),  # 15
        (-73.855, d16, None),
        (INF, 1.0, None),  # 17: stop
        (66.752, 2.49, (1.84666, 23.8)),
        (-170.746, 0.6, None),
        (52.894, 1.0, (1.90043, 37.4)),  # 20
        (29.273, 4.92, (1.497, 81.5)),
        (-70.437, 2.67, None),
        (-36.877, 0.05, (1.59022, 30.1)),
        (-37.75, 0.8, (2.001, 29.1)),
        (-159.049, d25, None),  # 25
        (18.192, 6.9, (1.497, 81.5)),
        (-122.358, 1.85, None),
        (34.893, 2.0, (1.854, 40.4)),
        (12.704, 8.7, (1.53775, 74.7)),
        (-41.343, d30, None),  # 30
        (201.365, 0.8, (1.6968, 55.5)),
        (16.529, 3.19, None),
        (33.474, 0.05, (1.59022, 30.1)),
        (29.97, 2.61, (1.69895, 30.1)),
        (91.279, d35, None),  # 35
        (-7374.962, 0.99, (1.84666, 23.8)),
        (18.843, 8.0, (1.95375, 32.3)),
        (-532.203, 13.62, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12535664B2/example-5")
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

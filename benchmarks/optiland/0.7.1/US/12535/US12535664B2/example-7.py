"""US12535664B2/example-7: zoom lens, 25 elements, 22.6 to 82.99 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d9, d16, d22, d25, d35, d37, d39, d44
    1: (22.6, 2.9, 0.8, 40.4, 3.25, 22.69, 2.5, 10.6, 4.31, 11.83),
    2: (43.42, 2.9, 14.07, 19.9, 5.48, 12.25, 1.19, 8.52, 8.53, 26.43),
    3: (82.99, 2.9, 30.07, 3.0, 5.28, 0.8, 2.4, 5.72, 26.79, 22.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 3.09065e-06, 8.97341e-10, 3.15334e-13, 0.0),
    33: (0.0, -8.20701e-06, -3.56263e-09, 1.99134e-12, 0.0),
    38: (0.0, 1.50567e-06, 6.57547e-09, -6.1531e-12, 5.36338e-15),
}  # fmt: skip


def rows(d9, d16, d22, d25, d35, d37, d39, d44):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (-110.0, 1.5, (1.816, 46.6)),  # 1
        (110.0, 3.07, None),
        (493.334, 1.8, (1.804, 46.5)),
        (70.906, 9.8, (1.59522, 67.7)),
        (-169.964, 0.15, None),  # 5
        (196.64, 4.95, (1.72916, 54.7)),
        (-211.777, 0.15, None),
        (79.76, 7.13, (1.72916, 54.7)),
        (-184.077, d9, None),
        (354.643, 1.2, (1.883, 40.8)),  # 10
        (27.676, 4.91, None),
        (2967.414, 1.0, (1.53775, 74.7)),
        (53.35, 3.57, None),
        (-80.75, 1.0, (1.43875, 94.7)),
        (37.143, 3.88, (1.85025, 30.1)),  # 15
        (344.923, d16, None),
        (INF, 1.0, None),  # 17: stop
        (72.562, 2.66, (1.84666, 23.9)),
        (372.885, 0.6, None),
        (57.431, 1.2, (1.95375, 32.3)),  # 20
        (35.76, 7.09, (1.51742, 52.4)),
        (-85.235, d22, None),
        (-43.596, 0.05, (1.59022, 30.1)),
        (-46.839, 1.2, (1.618, 63.4)),
        (-190.441, d25, None),  # 25
        (239.146, 8.65, (1.497, 81.5)),
        (-25.927, 1.19, (1.8515, 40.8)),
        (-4745.541, 0.15, None),
        (49.22, 8.85, (1.497, 81.5)),
        (-81.928, 0.15, None),  # 30
        (43.459, 9.11, (1.43875, 94.7)),
        (-90.43, 1.06, None),
        (93.586, 2.4, (1.854, 40.4)),
        (39.08, 9.51, (1.618, 63.4)),
        (-59.538, d35, None),  # 35
        (162.663, 1.2, (1.7725, 49.6)),
        (26.85, d37, None),
        (44.357, 3.99, (1.58913, 61.1)),
        (66.856, d39, None),
        (243.719, 8.35, (1.8081, 22.8)),  # 40
        (-33.555, 1.5, (1.497, 81.5)),
        (466.937, 4.35, None),
        (-38.492, 1.5, (1.92286, 20.9)),
        (-130.591, d44, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12535664B2/example-7")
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

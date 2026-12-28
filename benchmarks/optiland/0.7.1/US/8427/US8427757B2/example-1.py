"""US8427757B2/example-1: zoom lens, 13 elements, 5.1 to 48.99 mm, f/3.78 to 6.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d13, d16, d19
    1: (5.1, 3.78, 0.74, 16.65, 5.09, 0.41),
    2: (15.33, 4.03, 10.54, 6.85, 1.68, 3.82),
    3: (48.99, 6.47, 17.23, 0.16, -0.002, 5.498),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, -4.55193e-05, 2.1297e-07, -5.68692e-09, 3.58892e-11),
    6: (0.0, -4.03682e-05, 8.17547e-08, -4.79231e-09, 1.91112e-11),
    9: (0.022, -1.54045e-05, 8.5792e-05, -5.27561e-06, 1.28547e-07),
    10: (0.0, -0.000897191, 9.33285e-05, -5.04541e-06, 1.21119e-07),
    14: (-0.21, -0.000177237, -1.84408e-06, 1.91057e-07, -2.01819e-09),
    15: (-0.75, 2.90516e-06, -7.58964e-07, 1.91447e-07, -2.60774e-09),
    17: (-0.069, -0.000278165, 3.98997e-06, 2.69493e-07, 1.14659e-09),
}


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (59.401, 0.3, (2.00069, 25.46)),  # 1
        (13.48, 2.8, None),
        (INF, 12.0, (1.90366, 31.32)),
        (INF, 0.4, None),
        (1232.087, 1.62, (1.6935, 50.81)),  # 5
        (-22.751, 0.2, None),
        (18.049, 3.18, (1.497, 81.54)),
        (-37.859, d8, None),
        (-9.26, 0.3, (1.902, 25.1)),
        (8.56, 0.4, None),  # 10
        (13.967, 1.76, (1.94595, 17.98)),
        (-7.799, 0.3, (1.883, 40.76)),
        (17.106, d13, None),
        (9.276, 1.9, (1.64, 60.08)),
        (-32.298, 1.33, None),  # 15
        (INF, d16, None),  # 16: stop
        (12.089, 3.43, (1.497, 81.54)),
        (-5.538, 0.3, (1.81474, 37.03)),
        (-9.8, d19, None),
        (6676.747, 0.3, (2.00069, 25.46)),  # 20
        (4.278, 1.97, (1.48749, 70.23)),
        (86.346, 8.45, None),
        (27545.921, 0.3, (1.788, 47.37)),
        (11.263, 2.22, (2.00178, 19.32)),
        (-27.676, 0.2, None),  # 25
        (INF, 0.5, (1.5488, 67)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8427757B2/example-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

"""US8254035B2/embodiment-1: zoom lens, 13 elements, 4.79 to 22.71 mm, f/3.78 to 4.52. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d7, d14, d17, d20
    1: (4.79, 3.78, 0.458, 12.634, 5.828, 0.532),
    2: (10.87, None, 8.149, 4.953, 3.443, 2.811),
    3: (22.71, 4.52, 12.874, 0.5, 1, 5.065),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-3.2755, 0.000157343, -1.04566e-06, 1.48855e-08, -2.69615e-10),
    5: (-7.35104, 0.000263614, -3.04861e-06, -1.35431e-07, 1.52047e-09),
    6: (1.47213, 4.90784e-05, 1.72603e-06, -4.8976e-08, 2.42631e-11),
    7: (5.47482, -0.000149428, 8.69062e-06, -4.42315e-08, -6.02755e-10),
    15: (-16.6603, 5.77236e-05, -3.63069e-05, -8.37823e-07, -4.90414e-09),
    16: (15.62558, -0.000347778, -6.95884e-06, -1.55604e-06, 3.39121e-08),
    18: (-0.94317, -0.000273184, 6.06674e-06, -1.79591e-07, 1.75068e-08),
}  # fmt: skip


def rows(d7, d14, d17, d20):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (37.361, 0.5, (2.00069, 25.46)),  # 1
        (9.769, 2.151, None),
        (40000, 4.775, (1.525, 56.2)),
        (INF, 4.775, (1.525, 56.2)),
        (-24.613, 0.2, None),  # 5
        (16.5, 2.23, (1.59201, 67.02)),
        (-27.652, d7, None),
        (32.045, 0.419, (1.90366, 31.32)),
        (7.256, 0.868, None),
        (-88.8, 0.3, (1.6935, 53.34)),  # 10
        (7.312, 1.124, (1.94595, 17.98)),
        (127, 0.44, None),
        (-11.235, 0.473, (1.7552, 27.53)),
        (83.425, d14, None),
        (14.44, 1.894, (1.6935, 53.2)),  # 15
        (-21.724, 0.2, None),
        (INF, d17, None),  # 17: stop
        (10.628, 3.179, (1.59201, 67.02)),
        (-5.5, 0.57, (1.8061, 33.27)),
        (-10.53, d20, None),  # 20
        (31.383, 0.387, (2.00069, 25.46)),
        (5.624, 1.991, None),
        (11.135, 1.79, (1.497, 81.61)),
        (-45.327, 5.735, None),
        (INF, 0.3, (1.523, 58.6)),  # 25
        (INF, 2.35, None),
        (INF, 0.5, (1.55671, 58.56)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8254035B2/embodiment-1")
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

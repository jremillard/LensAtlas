"""US10816781B2/table-5: zoom lens, 16 elements, 4.43 to 310.1 mm, f/2.52 to 5.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d23, d26, d29, d33
    1: (4.43, 2.51999, 0.75, 47.5274, 2.92278, 5.0, 5.25664, 0.398742),
    2: (37.064, 5.81666, 30.71122, 8.76826, 35.9087, 8.0, 2.71478, 0.395142),
    3: (310.1, 5.6272, 94.88378, 1.87939, 20.00918, 18.01274, 0.3, 0.431937),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.1647, -4.6313e-05, -3.6242e-07, 2.9634e-09, 0.0),
    18: (0.0, 6.7198e-05, -4.0471e-07, 1.0833e-08, -6.1745e-11),
    27: (-1.5478, 2.257e-05, -1.3489e-06, 4.5185e-08, 0.0),
}  # fmt: skip


def rows(d7, d15, d23, d26, d29, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (332.6865, 2.3, (1.788, 47.35)),  # 1
        (68.7077, 7.9529, (1.437, 95.1)),
        (-792.4624, 0.1, None),
        (75.9597, 6.6, (1.4978, 82.57)),
        (1080.6696, 0.1, None),  # 5
        (95.1129, 5.2, (1.4978, 82.57)),
        (572.0061, d7, None),
        (52.5449, 1.0, (1.8348, 42.73)),
        (11.4702, 5.7, None),
        (-19.4639, 0.8, (1.816, 46.59)),  # 10
        (-138.4066, 0.1, None),
        (25.9493, 2.6314, (1.9459, 17.98)),
        (-143.3398, 1.5, None),
        (-21.1331, 0.7, (1.713, 53.94)),
        (85.8491, d15, None),  # 15
        (INF, 0.1, None),  # 16: stop
        (9.3923, 3.0788, (1.5533, 71.68)),
        (-154.0447, 2.1252, None),
        (20.7239, 1.0, (1.9108, 35.25)),
        (8.2675, 2.0, None),  # 20
        (10.2754, 0.5, (1.7859, 44.17)),
        (7.9325, 4.0, (1.4875, 70.32)),
        (-26.6811, d23, None),
        (44.3901, 2.2259, (1.5317, 48.78)),
        (-233.6852, 0.5, (1.4978, 82.57)),  # 25
        (12.9802, d26, None),
        (17.9809, 2.2407, (1.5891, 61.15)),
        (-20.0, 0.5, (1.7174, 29.57)),
        (-147.4991, d29, None),
        (INF, 0.21, (1.5168, 63.88)),  # 30
        (INF, 0.85, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10816781B2/table-5")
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

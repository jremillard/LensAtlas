"""US7911706B2/example-5: zoom lens, 12 elements, 4.76 to 19.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d13, d19, d24, d28; F/4 is assumed, no result depends on it
    1: (4.76, 4.0, 1.2308, 9.34, 8.5106, 5.2744, 0.601459),
    2: (10.8344, 4.0, 7.1168, 3.4541, 4.5925, 9.1924, 0.604517),
    3: (19.2, 4.0, 9.5209, 1.05, 1.1, 12.6849, 0.613972),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-8.6332, 8.1356e-05, -1.1855e-06, 1.091e-08, -6.9554e-11),
    10: (-10.0, 1.1174e-03, -4.2945e-05, 1.3369e-06, -3.3511e-09),
    14: (-0.5064, 1.6354e-04, 5.3401e-06, 9.863e-07, -2.7231e-08),
    21: (1.0477, 5.2136e-04, 6.2688e-07, 2.6776e-07, -1.2539e-08),
}  # fmt: skip


def rows(d8, d13, d19, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (17.2732, 0.8, (1.94594, 17.98)),  # 1
        (8.3539, 2.29, None),
        (22.2424, 0.8, (2.00069, 25.46)),
        (14.8265, 1.6, None),
        (INF, 8.8, (1.883, 40.76)),  # 5
        (INF, 0.3, None),
        (19.9314, 2.56, (1.76802, 49.24)),
        (-16.2242, d8, None),
        (-21.2094, 0.8, (1.85135, 40.1)),
        (9.8366, 1.0, None),  # 10
        (-34.3738, 0.8, (1.83481, 42.71)),
        (7.9969, 1.47, (1.94594, 17.98)),
        (-1158.0055, d13, None),
        (6.6673, 1.51, (1.59201, 67.05)),
        (-28.2642, 0.5, None),  # 15
        (INF, 0.5, None),  # 16: stop
        (11.6221, 1.85, (1.64, 60.08)),
        (-4.6955, 0.8, (1.883, 40.76)),
        (8.8567, d19, None),
        (9.5123, 2.5, (1.59201, 67.05)),  # 20
        (-12.9644, 0.2, None),
        (7.1445, 2.15, (1.497, 81.54)),
        (-85.613, 0.8, (1.79504, 28.54)),
        (5.8608, d24, None),
        (INF, 0.6, (1.54437, 70.51)),  # 25
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7911706B2/example-5")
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

"""US12717124B2/example-6: zoom lens, 25 elements, 7.59 to 142.12 mm, f/1.86 to 2.33. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34

POSITIONS = {  # focal length, F-number, d14, d16, d23, d28, d33
    1: (7.59, 1.86, 0.68, 5.69, 48.75, 0.48, 1.84),
    2: (28.0, 1.86, 30.34, 6.36, 4.67, 6.93, 9.15),
    3: (142.12, 2.33, 47.42, 6.75, 0.92, 0.91, 1.44),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    15: (5.77186, 1.18045e-05, -6.71623e-08, 2.13999e-09, -3.16064e-11, 2.17359e-13, -5.78315e-16, 2.69802e-19),
    29: (0.288907, -4.7707e-06, 1.2251e-08, -2.4226e-11, 8.2721e-14, -9.28306e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d14, d16, d23, d28, d33):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (-156.772, 1.76, (1.95142, 35)),  # 1
        (163.36, 4.16, None),
        (444.747, 7.24, (1.43387, 95.1)),
        (-177.685, 0.2, None),
        (365.994, 6.35, (1.43387, 95.1)),  # 5
        (-218.485, 0.2, None),
        (724.443, 5.27, (1.43387, 95.1)),
        (-206.309, 5.87, None),
        (120.405, 9.67, (1.43387, 95.1)),
        (-248.81, 0.2, None),  # 10
        (142.232, 8.09, (1.43387, 95.1)),
        (-326.983, 0.12, None),
        (47.9, 6.08, (1.76385, 48.5)),
        (69.099, d14, None),
        (57.98, 0.8, (2.0509, 26.9)),  # 15
        (12.8, d16, None),
        (-24.245, 0.6, (1.883, 40.8)),
        (92.055, 6.27, (1.89286, 20.4)),
        (-10.207, 0.6, (2.001, 29.1)),
        (-777.391, 0.18, None),  # 20
        (53.242, 6.69, (1.74077, 27.8)),
        (-14.429, 0.6, (2.001, 29.1)),
        (-41.178, d23, None),
        (-175.401, 0.75, (1.72916, 54.7)),
        (34.028, 5.06, (1.84666, 23.8)),  # 25
        (-972.607, 2.78, None),
        (-28.02, 0.75, (1.883, 40.8)),
        (-130.14, d28, None),
        (101.546, 7.21, (1.72916, 54.7)),
        (-30.215, 0.15, None),  # 30
        (-409.639, 7.29, (1.497, 81.5)),
        (-19.826, 1.0, (1.76634, 35.8)),
        (-46.232, d33, None),
        (INF, 35.51, None),  # 34: stop
        (70.577, 5.06, (1.76182, 26.5)),  # 35
        (-83.437, 1.18, None),
        (110.512, 1.0, (1.95375, 32.3)),
        (21.406, 4.59, (1.54814, 45.8)),
        (58.48, 0.2, None),
        (39.198, 7.93, (1.54814, 45.8)),  # 40
        (-21.667, 1.0, (2.001, 29.1)),
        (71119.271, 0.33, None),
        (90.105, 7.13, (1.64, 60.1)),
        (-32.485, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),  # 45
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12717124B2/example-6")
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

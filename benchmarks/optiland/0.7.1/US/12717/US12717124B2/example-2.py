"""US12717124B2/example-2: zoom lens, 24 elements, 7.59 to 144.12 mm, f/1.86 to 2.32. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 32

POSITIONS = {  # focal length, F-number, d12, d14, d21, d26, d31
    1: (7.59, 1.86, 0.68, 5.69, 48.75, 0.48, 1.84),
    2: (28.04, 1.86, 30.34, 6.36, 4.67, 6.96, 9.12),
    3: (144.12, 2.32, 47.42, 6.75, 0.92, 1.01, 1.34),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    13: (0.8954, 1.52201e-05, -4.60562e-08, 1.45116e-09, -1.39011e-11, 4.49529e-15, 6.84225e-16, -2.5457e-18),
    27: (0.288907, -4.7707e-06, 1.2251e-08, -2.4226e-11, 8.2721e-14, -9.28306e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d14, d21, d26, d31):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-146.951, 1.76, (1.95375, 32.3)),  # 1
        (234.314, 3.53, None),
        (819.7, 9.2, (1.43387, 95.1)),
        (-117.494, 0.2, None),
        (236.999, 7.52, (1.43387, 95.1)),  # 5
        (-181.707, 5.62, None),
        (144.784, 7.89, (1.43387, 95.1)),
        (-337.399, 0.2, None),
        (141.741, 7.62, (1.43387, 95.1)),
        (-381.222, 0.15, None),  # 10
        (50.506, 6.72, (1.76385, 48.5)),
        (85.884, d12, None),
        (54.357, 0.8, (2.0509, 26.9)),
        (12.766, d14, None),
        (-21.871, 0.6, (1.883, 40.8)),  # 15
        (87.98, 6.1, (1.89286, 20.4)),
        (-10.338, 0.6, (2.001, 29.1)),
        (343.399, 0.14, None),
        (49.74, 6.64, (1.74077, 27.8)),
        (-12.717, 0.6, (2.001, 29.1)),  # 20
        (-33.076, d21, None),
        (-175.401, 0.75, (1.72916, 54.7)),
        (34.028, 5.06, (1.84666, 23.8)),
        (-972.607, 2.78, None),
        (-28.02, 0.75, (1.883, 40.8)),  # 25
        (-130.14, d26, None),
        (101.546, 7.21, (1.72916, 54.7)),
        (-30.215, 0.15, None),
        (-409.639, 7.29, (1.497, 81.5)),
        (-19.826, 1.0, (1.76634, 35.8)),  # 30
        (-46.232, d31, None),
        (INF, 35.51, None),  # 32: stop
        (70.577, 5.06, (1.76182, 26.5)),
        (-83.437, 1.18, None),
        (110.512, 1.0, (1.95375, 32.3)),  # 35
        (21.406, 4.59, (1.54814, 45.8)),
        (58.48, 0.2, None),
        (39.198, 7.93, (1.54814, 45.8)),
        (-21.667, 1.0, (2.001, 29.1)),
        (71119.271, 0.33, None),  # 40
        (90.105, 7.13, (1.64, 60.1)),
        (-32.487, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.13, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12717124B2/example-2")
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

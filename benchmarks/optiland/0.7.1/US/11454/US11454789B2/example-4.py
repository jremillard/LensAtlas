"""US11454789B2/example-4: zoom lens, 16 elements, 18.55 to 193.9 mm, f/3.61 to 6.5. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d12, d22, d25, d29
    1: (18.55, 3.61, 0.8, 25.0609, 1.4142, 13.1237, 9.6525),
    2: (52.64, 4.89, 27.7331, 9.2962, 4.2899, 10.248, 25.9531),
    3: (193.9, 6.5, 61.4618, 1.4096, 1.4432, 13.0947, 48.5604),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, -4.0460023e-20, -5.4813332e-06, -1.7997128e-06, 2.9029425e-08, 1.0848018e-08, -6.6265476e-10, -6.3301629e-12, 8.2732875e-13),
    7: (0.0, -6.2743181e-20, 5.506717e-06, -3.36266e-06, 9.5272012e-08, 1.8577971e-08, -1.9850317e-09, -9.2540789e-11, 7.0215557e-12),
    11: (0.0, -8.6736174e-20, 1.2135932e-04, -1.7270359e-05, -8.0767231e-07, 3.4201457e-07, -7.8355569e-09, -1.8165868e-09, 8.4116137e-11),
    12: (0.0, 8.6736174e-20, 7.4142589e-05, -1.5725204e-05, -8.7833246e-07, 3.0515167e-07, -4.6897881e-09, -1.8414489e-09, 7.1334995e-11),
    14: (0.0, 0.0, -2.5198934e-05, 5.2340586e-06, -9.0664943e-07, 7.9119502e-09, 1.3257787e-08, -5.402293e-10, -1.2942588e-10),
    15: (0.0, 0.0, 3.4104233e-05, 3.2369126e-06, -5.31498e-08, 3.5334516e-09, 4.7585946e-09, -4.4041304e-10, -7.0978248e-11),
    21: (0.0, 0.0, -3.7818792e-05, -2.3682105e-05, 1.0272849e-05, -2.5006756e-06, 3.7220504e-07, -3.1657548e-08, 1.0915494e-09),
    22: (0.0, -1.3877788e-18, 4.6444213e-05, -1.8958088e-05, 7.1023268e-06, -1.6729435e-06, 2.5537033e-07, -2.2721376e-08, 8.1404195e-10),
}  # fmt: skip


def rows(d5, d12, d22, d25, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (75.05563, 1.7, (1.72825, 28.46)),  # 1
        (50.72147, 7.51, (1.497, 81.61)),
        (607.18165, 0.15, None),
        (76.64402, 3.699, (1.618, 63.33)),
        (211.18452, d5, None),  # 5
        (35.7743, 1.6, (1.7645, 49.1)),
        (10.74477, 7.143, None),
        (-65.85876, 0.71, (1.8515, 40.78)),
        (484.98624, 3.608, (1.89286, 20.36)),
        (-24.91488, 0.631, None),  # 10
        (-18.29839, 0.7, (1.854, 40.38)),
        (-99.89126, d12, None),
        (INF, 0.8, None),  # 13: stop
        (16.65339, 5.103, (1.58313, 59.38)),
        (-91.61794, 0.15, None),  # 15
        (34.45472, 4.823, (1.48749, 70.24)),
        (-15.77507, 0.15, None),
        (-22.63906, 0.6, (1.762, 40.1)),
        (11.73467, 3.01, (1.497, 81.54)),
        (24.24847, 2.0, None),  # 20
        (16.20044, 4.921, (1.4971, 81.56)),
        (-22.05615, d22, None),
        (1774.57843, 2.0, (1.85026, 32.27)),
        (-32.27646, 0.61, (1.618, 63.33)),
        (15.77366, d25, None),  # 25
        (-30.38987, 1.0, (1.59551, 39.24)),
        (-113.69277, 0.15, None),
        (33.28456, 3.986, (1.51823, 58.9)),
        (-309.67068, d29, None),
        (INF, 0.6, (1.54763, 54.99)),  # 30
        (INF, 0.81, None),
        (INF, 0.35, (1.54763, 54.99)),
        (INF, 0.6, (1.54763, 54.99)),
        (INF, 0.6, (1.54763, 54.99)),
        (INF, 0.5, None),  # 35
        (INF, 0.7, (1.49784, 54.95)),
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11454789B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))

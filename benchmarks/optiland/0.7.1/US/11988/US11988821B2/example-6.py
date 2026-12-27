"""US11988821B2/example-6: zoom lens, 29 elements, 19.678 to 49.987 mm, f/2.75 to 2.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, d17, d27, d30, d38
    1: (19.678, 2.75, 1.4, 23.201, 6.261, 20.006),
    2: (49.987, 2.76, 46.184, 1.403, 1.882, 1.399),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.5818185e-06, -9.7587178e-09, 1.0235792e-11, -5.5857009e-15, -3.8336479e-20, 1.4349002e-21, 1.6395797e-25, -7.1651574e-28, 2.3214186e-31),
    3: (0.0, -6.1735664e-06, 7.5718943e-10, 4.5585013e-12, -1.3025374e-14, 6.8098039e-18, 9.0518001e-21, -4.4671387e-24, -1.294719e-26, 9.5625929e-30),
    16: (0.0, -4.6455558e-07, -7.0210851e-11, 2.6250912e-14, 1.5577569e-17, -1.6336385e-19, 1.0474328e-22, 7.4281621e-26, 9.0193214e-29, -1.5714851e-31),
    18: (0.0, -3.1654885e-18, 1.0129261e-09, -1.0383995e-11, 4.4782513e-14, -7.6419691e-17, -6.5422655e-20, 5.5595799e-22, -1.6864692e-25, -1.9255531e-27),
}  # fmt: skip


def rows(d17, d27, d30, d38):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (4658.4533, 2.4, (1.8061, 33.27)),  # 1
        (36.0167, 11.507, None),
        (52.98199, 1.8, (1.90366, 31.31)),
        (40.32245, 13.4, None),
        (-96.47107, 1.904, (1.804, 46.53)),  # 5
        (609.35772, 4.403, None),
        (93.857, 6.084, (1.72151, 29.23)),
        (4654.34824, 5.395, None),
        (-677.98372, 5.267, (1.437, 95.1)),
        (-90.84712, 0.608, None),  # 10
        (159.29334, 1.801, (1.64769, 33.79)),
        (118.69306, 10.319, None),
        (70.21754, 1.801, (1.80518, 25.42)),
        (47.67833, 12.156, (1.437, 95.1)),
        (-304.22221, 0.24, None),  # 15
        (133.22589, 8.189, (1.6968, 55.53)),
        (-92.08813, d17, None),
        (134.2749, 1.101, (1.90366, 31.31)),
        (29.92023, 4.657, None),
        (-617.52558, 0.9, (1.744, 44.79)),  # 20
        (370.09611, 0.237, None),
        (109.53799, 0.911, (1.497, 81.61)),
        (28.4276, 5.379, (1.85478, 24.8)),
        (302.36279, 2.52, None),
        (-56.50394, 1.208, (1.84666, 23.78)),  # 25
        (-76.5074, 1.0, (1.8485, 43.79)),
        (-512.76985, d27, None),
        (-1021.16867, 5.138, (1.57501, 41.5)),
        (-33.82126, 0.9, (1.6956, 59.05)),
        (369.62456, d30, None),  # 30
        (INF, 1.508, None),  # 31: stop
        (95.47614, 3.673, (1.85025, 30.05)),
        (-201.24638, 0.42, None),
        (501.4887, 2.067, (1.72151, 29.23)),
        (-240.81131, 1.658, None),  # 35
        (156.01005, 8.009, (1.53775, 74.7)),
        (-36.16375, 0.9, (1.8044, 39.58)),
        (-699.93002, d38, None),
        (57.09054, 7.879, (1.497, 81.61)),
        (-64.68203, 0.618, None),  # 40
        (99.99175, 1.082, (1.8485, 43.79)),
        (49.06005, 4.891, (1.84666, 23.83)),
        (503.3222, 0.243, None),
        (49.43173, 8.04, (1.59522, 67.73)),
        (-45.64263, 1.2, (1.92119, 23.96)),  # 45
        (31.61098, 2.823, None),
        (94.06242, 8.829, (1.497, 81.61)),
        (-23.34029, 0.9, (1.881, 40.14)),
        (-1236.44765, 2.836, None),
        (202.52382, 6.401, (1.54814, 45.78)),  # 50
        (-44.30752, 2.0, None),
        (INF, 3.62, (1.5168, 64.2)),
        (INF, 44.416, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11988821B2/example-6")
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

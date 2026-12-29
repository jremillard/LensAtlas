"""US8482862B2/example-2: microscope zoom lens, 15 elements, 56 to 1008 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d13, d18
    1: (3.67213, 3.0603, 51.8376, 59.1889, 3.1509),
    2: (14.3562, 41.162, 13.7359, 33.3335, 29.0064),
    3: (23.9259, 51.5094, 3.3885, 3.3893, 58.9505),
}


def rows(d5, d12, d13, d18):
    """Radius, thickness, index."""
    return [
        (1096.3408, 1.5, 1.744),  # 1
        (44.998, 3.7, 1.56907),
        (-140.512, 0.2, None),
        (46.813, 3.0, 1.49782),
        (-5381.3812, d5, None),  # 5
        (-53.7185, 1.5, 1.804),
        (21.8338, 1.1, None),
        (-61.5539, 1.5, 1.804),
        (INF, 0.2, None),
        (26.409, 3.2, 1.738),  # 10
        (-26.409, 1.0, 1.5924),
        (39.7526, d12, None),
        (INF, d13, None),
        (117.695, 2.0, 1.56907),
        (-176.2328, 0.2, None),  # 15
        (55.968, 1.5, 1.738),
        (24.995, 3.6, 1.56907),
        (-96.3689, d18, None),
        (-79.4787, 1.5, 1.603001),
        (161.8346, 0.2, None),  # 20
        (19.3029, 2.8, 1.5927),
        (71.514, 4.7, 1.804),
        (18.5019, 7.0, None),
        (212.0, 3.0, 1.49782),
        (-65.1, 2.0, 1.57501),  # 25
        (-150.0, 2.0, None),
        (INF, 22.0, 1.56883),
        (INF, 183.6218, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8482862B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))

"""US8482862B2/example-1: microscope zoom lens, 16 elements, 50.4 to 1260 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d12, d17
    1: (3.03432, 2.4981, 57.5693, 66.314, 2.999),
    2: (13.485, 45.3527, 14.7147, 39.6074, 29.7057),
    3: (25.1698, 57.1127, 2.9547, 2.9856, 66.3274),
}


def rows(d5, d11, d12, d17):
    """Radius, thickness, index."""
    return [
        (287.56, 1.4, 1.83481),  # 1
        (51.303, 3.5, 1.49782),
        (-170.2215, 0.15, None),
        (49.6124, 3.1, 1.5924),
        (INF, d5, None),  # 5
        (-89.0973, 1.0, 1.90265),
        (24.8006, 1.9, None),
        (-37.0305, 1.8, 1.49782),
        (22.2208, 3.3, 1.738),
        (-22.2208, 1.0, 1.729157),  # 10
        (INF, d11, None),
        (INF, d12, None),
        (84.9551, 3.6, 1.49782),
        (-84.9551, 0.15, None),
        (56.4259, 1.3, 1.720467),  # 15
        (26.564, 3.1, 1.49782),
        (-143.7045, d17, None),
        (-105.2698, 1.4, 1.49782),
        (105.2698, 0.3, None),
        (18.7056, 3.7, 1.5927),  # 20
        (-204.547, 1.4, 1.83481),
        (19.6043, 7.0, 1.48749),
        (19.5959, 7.0, None),
        (212.0, 3.0, 1.49782),
        (-65.1, 2.0, 1.57501),  # 25
        (-150.0, 2.0, None),
        (INF, 22.0, 1.56883),
        (INF, 183.62535, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8482862B2/example-1")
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

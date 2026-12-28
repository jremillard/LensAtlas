"""US6335833B1/embodiment-2: microscope zoom lens, 14 elements, 63 to 828 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d5, d10, d15
    1: (3.1429, 1.3, 98.383, 2.45),
    2: (10.85, 26.022, 53.308, 22.808),
    3: (41.388, 38.363, 4.082, 59.693),
}


def rows(d5, d10, d15):
    """Radius, thickness, index."""
    return [
        (60.616, 2.8, 1.51633),  # 1
        (-96.81, 0.3, None),
        (97.414, 2.9, 1.48749),
        (-65.374, 2.0, 1.801),
        (383.356, d5, None),  # 5
        (-67.53, 1.76, 1.60311),
        (14.152, 3.45, 1.7552),
        (33.278, 3.7675, None),
        (-90.558, 3.75, 1.6779),
        (49.406, d10, None),  # 10
        (138.499, 1.9, 1.78472),
        (45.715, 2.58, 1.48749),
        (-82.286, 0.275, None),
        (62.538, 1.95, 1.48749),
        (-75.75, d15, None),  # 15
        (-104.855, 1.65, 1.6516),
        (38.0, 1.78, 1.76182),
        (82.527, 5.0, None),
        (40.647, 3.0, 1.52249),
        (190.448, 2.097, None),  # 20
        (35.524, 3.5, 1.48749),
        (INF, 2.0, 1.57099),
        (26.819, 27.0, None),
        (INF, 100.0, 1.51633),
        (INF, 28.5, None),  # 25
        (INF, 65.0, 1.56883),
        (INF, 19.6031, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US6335833B1/embodiment-2")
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

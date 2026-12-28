"""US6335833B1/embodiment-1: microscope zoom lens, 14 elements, 63 to 828 mm. Optiland 0.7.1.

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
    1: (3.1424, 1.3, 98.453, 2.45),
    2: (10.856, 26.037, 53.319, 22.846),
    3: (41.393, 38.369, 4.083, 59.751),
}


def rows(d5, d10, d15):
    """Radius, thickness, index."""
    return [
        (53.134, 2.78, 1.51633),  # 1
        (-82.82, 0.3, None),
        (111.588, 3.0, 1.51633),
        (-53.373, 1.9, 1.834),
        (290.084, d5, None),  # 5
        (-61.961, 1.8, 1.58913),
        (15.248, 3.54, 1.80518),
        (30.023, 3.698, None),
        (-95.274, 3.47, 1.6779),
        (51.382, d10, None),  # 10
        (247.551, 2.05, 1.7552),
        (48.601, 2.78, 1.51633),
        (-75.142, 0.25, None),
        (63.249, 1.9, 1.497),
        (-78.439, d15, None),  # 15
        (-93.353, 1.65, 1.60311),
        (36.086, 1.68, 1.7552),
        (73.754, 5.0, None),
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
    lens = Optic("US6335833B1/embodiment-1")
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

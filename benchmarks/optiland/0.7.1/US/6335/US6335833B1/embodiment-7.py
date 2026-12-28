"""US6335833B1/embodiment-7: microscope zoom lens, 14 elements, 63 to 828 mm. Optiland 0.7.1.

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
    1: (3.1427, 1.3, 98.43, 2.45),
    2: (10.86, 26.023, 53.33, 22.828),
    3: (41.404, 38.341, 4.157, 59.682),
}


def rows(d5, d10, d15):
    """Radius, thickness, index."""
    return [
        (51.353, 2.86, 1.51633),  # 1
        (-102.622, 0.3, None),
        (115.903, 2.96, 1.497),
        (-61.889, 1.91, 1.834),
        (425.779, d5, None),  # 5
        (-75.253, 1.69, 1.6779),
        (14.571, 3.54, 1.80518),
        (34.593, 4.2544, None),
        (-165.633, 1.77, 1.741),
        (52.037, d10, None),  # 10
        (161.506, 1.98, 1.80518),
        (52.287, 2.68, 1.497),
        (-79.619, 0.385, None),
        (66.8, 2.93, 1.51633),
        (-82.125, d15, None),  # 15
        (-100.561, 1.76, 1.6516),
        (41.701, 1.8, 1.80518),
        (82.069, 5.0, None),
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
    lens = Optic("US6335833B1/embodiment-7")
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

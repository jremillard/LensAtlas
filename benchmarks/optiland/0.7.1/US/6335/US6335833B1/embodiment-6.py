"""US6335833B1/embodiment-6: microscope zoom lens, 14 elements, 63 to 828 mm. Optiland 0.7.1.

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
    1: (3.1427, 1.449, 98.526, 2.455),
    2: (10.774, 25.994, 53.696, 22.739),
    3: (41.413, 38.389, 4.122, 59.917),
}


def rows(d5, d10, d15):
    """Radius, thickness, index."""
    return [
        (55.775, 2.77, 1.497),  # 1
        (-113.831, 0.3, None),
        (151.399, 3.0, 1.56883),
        (-57.905, 1.87, 1.801),
        (784.659, d5, None),  # 5
        (-70.517, 1.78, 1.6393),
        (14.179, 3.6, 1.80518),
        (46.389, 4.4411, None),
        (-83.725, 2.26, 1.6779),
        (34.852, d10, None),  # 10
        (495.28, 1.94, 1.72342),
        (27.061, 2.66, 1.56883),
        (-130.922, 0.25, None),
        (48.114, 2.0, 1.48749),
        (-54.903, d15, None),  # 15
        (-97.008, 1.7, 1.70154),
        (31.924, 2.0, 1.7847),
        (101.307, 5.0, None),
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
    lens = Optic("US6335833B1/embodiment-6")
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

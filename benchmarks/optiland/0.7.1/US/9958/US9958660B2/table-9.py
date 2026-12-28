"""US9958660B2/table-9: microscope relay lens, 13 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d10, d15, d18
    1: (1.0, 70.114, 16.659, 46.728, 1.228),
    2: (1.0, 70.114, 34.385, 16.115, 14.115),
    3: (1.0, 70.114, 37.752, 2.085, 24.777),
}


def rows(d10, d15, d18):
    """Radius, thickness, index."""
    return [
        (INF, 3.3, 1.7552),  # 1
        (139.516, 5.7, 1.48749),
        (-54.286, 0.5, None),
        (INF, 3.5, 1.48749),
        (-134.08, d18, None),  # 5
        (94.281, 5.6, 1.618),
        (-69.577, 4.0, 1.80518),
        (-150.935, d15, None),
        (16.28, 4.6, 1.7495),
        (-27.718, 2.7, 1.53172),  # 10
        (15.482, 3.362, None),
        (-19.11, 2.0, 1.7552),
        (19.11, d10, None),
        (78.37, 2.4, 1.7552),
        (29.857, 5.3, 1.48749),  # 15
        (-36.574, 0.579, None),
        (34.901, 3.4, 1.713),
        (149.6, 53.64, None),
        (INF, 30.354, None),
        (-73.84, 4.0, 1.7552),  # 20
        (99.22, 5.9, 1.60311),
        (-34.779, -52.832, None),
        (INF, -0.00244, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance):
    lens = Optic("US9958660B2/table-9")
    lens.surfaces.add(index=0, thickness=distance)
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
for position, (epd, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd, distance)
    out[f"m_{position}"] = abs(value(lens.paraxial.magnification()))
print(json.dumps(out))

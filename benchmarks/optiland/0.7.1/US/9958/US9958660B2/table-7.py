"""US9958660B2/table-7: microscope relay lens, 16 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d14, d20, d22
    1: (1.0, 63.796, 5.133, 28.58, 32.378),
    2: (1.0, 76.974, 12.793, 16.33, 23.79),
    3: (1.0, 63.301, 52.378, 2.183, 12.025),
}


def rows(d14, d20, d22):
    """Radius, thickness, index."""
    return [
        (98.616, 3.2, 1.755),  # 1
        (31.39, 9.0, 1.603),
        (-48.806, 1.0, None),
        (55.86, 6.0, 1.603),
        (-55.86, 2.8, 1.738),  # 5
        (164.406, d22, None),
        (44.483, 3.5, 1.43875),
        (8115.61, d20, None),
        (INF, 3.2, 1.738),
        (-20.648, 1.5, 1.59522),  # 10
        (42.278, 1.532, None),
        (-30.155, 1.5, 1.741),
        (52.382, 3.0, 1.755),
        (46.096, d14, None),
        (INF, 2.5, 1.738),  # 15
        (31.656, 7.0, 1.43875),
        (-31.656, 0.5, None),
        (41.888, 5.5, 1.43875),
        (-50.273, 0.3, None),
        (33.22, 5.0, 1.43875),  # 20
        (INF, 33.0, None),
        (INF, 34.0, None),
        (-13.682, 5.5, 1.755),
        (-107.961, 10.0, 1.603),
        (-28.324, 2.5, None),  # 25
        (-58.102, 6.5, 1.43875),
        (-26.891, -90.429, None),
        (INF, -0.00356, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance):
    lens = Optic("US9958660B2/table-7")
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

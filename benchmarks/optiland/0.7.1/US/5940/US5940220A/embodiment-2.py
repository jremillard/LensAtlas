"""US5940220A/embodiment-2: microscope objective, 15 elements, 3.33 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d11, d15
    1: (4.662, 1.07, 9.58),
    2: (4.662, 3.2, 7.45),
    3: (4.662, 6.02, 4.63),
}


def rows(d11, d15):
    """Radius, thickness, index."""
    return [
        (46.781, 1.1, 1.5186),  # 1
        (4.202, 2.45, 1.62004),
        (-15.134, 1.0, 1.5186),
        (9.343, 3.25, None),
        (-4.971, 2.35, 1.60342),  # 5
        (13.774, 7.0, 1.43385),
        (-9.733, d15, None),
        (50.069, 3.5, 1.49782),
        (-9.292, 1.2, 1.6968),
        (16.261, 3.2, 1.56384),  # 10
        (-31.22, d11, None),
        (30.244, 3.8, 1.43385),
        (-16.53, 1.1, 1.57501),
        (27.666, 3.4, 1.49782),
        (-28.808, 0.2, None),  # 15
        (25.366, 1.3, 1.54814),
        (11.594, 4.8, 1.49782),
        (-57.931, 0.2, None),
        (10.199, 2.95, 1.49782),
        (23.165, 0.2, None),  # 20
        (7.414, 6.07, 1.713),
        (8.624, 3.11614, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5940220A/embodiment-2")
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
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))

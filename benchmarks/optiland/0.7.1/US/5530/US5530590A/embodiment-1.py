"""US5530590A/embodiment-1: microscope objective, 13 elements, 2.892 mm, NA 1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d5, d9
    1: (6.6516, 0.85, 0.352),
    2: (6.6516, 0.802, 0.4),
    3: (6.6516, 0.752, 0.45),
}


def rows(d5, d9):
    """Radius, thickness, index."""
    return [
        (6.9216, 3.9133, 1.59551),  # 1
        (-76.253, 2.8593, 1.49831),
        (3.6364, 1.5801, None),
        (-4.1061, 7.7834, 1.52944),
        (5.3902, 6.7, 1.497),  # 5
        (-8.7057, 0.12, None),
        (19.6199, 1.0012, 1.6134),
        (5.4177, 5.8, 1.43875),
        (-6.4029, 1.1, 1.7865),
        (-15.4103, d9, None),  # 10
        (7.8211, 3.7, 1.43875),
        (-202.1692, 1.15, 1.7865),
        (6.3, 4.8, 1.43875),
        (-10.1548, d5, None),
        (9.5242, 2.4, 1.7865),  # 15
        (-54.9121, 0.2, None),
        (2.66, 2.7155, 1.7865),
        (0.8003, 0.69, 1.50378),
        (INF, 0.26937, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5530590A/embodiment-1")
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

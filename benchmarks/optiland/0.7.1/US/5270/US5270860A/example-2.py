"""US5270860A/example-2: microscope objective, 15 elements, 4.5 mm, NA 0.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d5, d8
    1: (8.37, 0.886, 1.039),
    2: (8.37, 1.325, 0.6),
    3: (8.37, 0.38, 1.545),
}


def rows(d5, d8):
    """Radius, thickness, index."""
    return [
        (6.2181, 2.1, 1.80518),  # 1
        (7.4999, 1.3, None),
        (25.3511, 1.2, 1.6134),
        (4.5931, 3.5, None),
        (-5.0966, 1.0, 1.50847),  # 5
        (-74.9219, 3.6071, 1.56907),
        (-7.5255, 0.3, None),
        (-155.5193, 1.2, 1.5213),
        (11.2928, 6.95, 1.43875),
        (-9.8594, 1.2, 1.6134),  # 10
        (-24.963, 0.2, None),
        (20.8386, 3.3, 1.43875),
        (-45.2966, 0.2, None),
        (12.2118, 6.9, 1.56907),
        (-12.8471, 1.0, 1.6134),  # 15
        (-182.5902, d8, None),
        (71.9786, 3.0, 1.43875),
        (-10.8819, 1.0, 1.6134),
        (-70.1918, d5, None),
        (62.2689, 1.0, 1.61659),  # 20
        (11.8475, 2.2, 1.43875),
        (-322.6537, 0.1, None),
        (2.9979, 3.7913, 1.7865),
        (3.1143, 0.32184, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5270860A/example-2")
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
    if position == 1:  # the only setting with a printed focal length
        out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))

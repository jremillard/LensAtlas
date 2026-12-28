"""US5270860A/example-1: microscope objective, 13 elements, 4.5 mm, NA 0.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d2, d5
    1: (8.37, 1.105, 1.132),
    2: (8.37, 1.679, 0.558),
    3: (8.37, 0.38, 1.857),
}


def rows(d2, d5):
    """Radius, thickness, index."""
    return [
        (6.4048, 2.1, 1.80518),  # 1
        (8.1822, 1.3, None),
        (38.7016, 1.2, 1.6134),
        (4.8421, 3.1711, None),
        (-5.1093, 1.0, 1.50847),  # 5
        (208.4228, 5.2, 1.56907),
        (-7.758, 0.3, None),
        (136.8173, 1.2, 1.5213),
        (11.8836, 7.6, 1.43875),
        (-8.1664, 1.2, 1.6134),  # 10
        (-30.1059, 0.2, None),
        (17.3464, 3.3, 1.43875),
        (-49.1, 0.2, None),
        (10.1918, 6.9, 1.56907),
        (-12.1967, 1.2, 1.6134),  # 15
        (31.9094, d5, None),
        (79.0395, 3.0, 1.43875),
        (-9.917, 1.0, 1.6134),
        (-55.8093, d2, None),
        (3.1015, 3.8173, 1.7865),  # 20
        (3.4694, 0.32175, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5270860A/example-1")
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

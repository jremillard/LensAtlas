"""US5532878A/embodiment-1: microscope objective, 14 elements, 2.67 mm, NA 1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d8, d15
    1: (6.408, 0.4, 1.725),
    2: (6.408, 1.35, 0.775),
    3: (6.408, 1.725, 0.4),
}


def rows(d8, d15):
    """Radius, thickness, index."""
    return [
        (6.864, 2.35, 1.6165),  # 1
        (-10.914, 2.4, 1.6968),
        (4.661, 2.1, None),
        (-3.921, 5.7, 1.52682),
        (39.358, 4.8, 1.49782),  # 5
        (-7.908, d15, None),
        (-34.838, 0.9, 1.64831),
        (19.32, 6.1, 1.43388),
        (-7.457, 1.85, 1.744),
        (-12.853, 0.1, None),  # 10
        (15.78, 5.6, 1.43388),
        (-18.742, 1.1, 1.61266),
        (-56.528, d8, None),
        (9.973, 6.5, 1.49782),
        (-17.206, 0.9, 1.67163),  # 15
        (42.378, 0.1, None),
        (6.9, 2.75, 1.49782),
        (16.706, 0.05, None),
        (3.267, 3.15, 1.90265),
        (1.261, 0.85, 1.45847),  # 20
        (INF, 0.2332, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5532878A/embodiment-1")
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

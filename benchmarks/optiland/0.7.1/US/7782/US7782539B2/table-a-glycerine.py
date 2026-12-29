"""US7782539B2/table-a-glycerine: microscope objective, 10 elements, 6.58 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1

POSITIONS = {  # entrance pupil diameter, A0, A1, A2, CG
    1: (10.535, 0.769, 0.495, 5.16, 0.0),
    2: (10.521, 0.6, 0.521, 5.106, 0.17),
}


def rows(A0, A1, A2, CG):
    """Radius, thickness, index."""
    return [
        (INF, 0.15, None),  # 1: stop
        (7.3918, 2.83, 1.597),
        (6.5879, 4.2, None),
        (-6.8786, 7.0, 1.82),
        (-10.145, 0.356, None),  # 5
        (175.29, 1.1, 1.617),
        (7.6076, 5.8, 1.53),
        (-24.057, 0.1, None),
        (14.227, 5.0, 1.53),
        (-8.9125, 1.1, 1.641),  # 10
        (34.475, 2.3, None),
        (-10.292, 4.5, 1.551),
        (-10.145, A2, None),
        (10.984, 2.0, 1.53),
        (-43.401, A1, None),  # 15
        (5.233, 4.99, 1.888),
        (1.3725, 0.5, 1.489),
        (INF, A0, 1.4746),
        (INF, CG, 1.525),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7782539B2/table-a-glycerine")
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
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

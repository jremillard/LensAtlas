"""US7199938B2/table-7: microscope objective, 14 elements, 1.21 mm, NA 1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d9, d12
    1: (3.509, 0.58515, 0.54485),
    2: (3.509, 0.7, 0.43),
    3: (3.509, 0.81577, 0.31423),
}


def rows(d9, d12):
    """Radius, thickness, index."""
    return [
        (6.193, 2.616, 1.673),  # 1
        (-7.7916, 3.696, 1.51633),
        (1.485, 2.8153, None),
        (-1.8523, 1.0, 1.63775),
        (4.6361, 4.9786, 1.497),  # 5
        (-4.323, 1.0221, None),
        (-26.999, 1.4051, 1.63775),
        (9.591, 5.1007, 1.497),
        (-7.2943, d12, None),
        (24.3361, 1.4979, 1.755),  # 10
        (6.2339, 3.9663, 1.43875),
        (-22.6623, d9, None),
        (10.309, 4.6473, 1.43875),
        (-7.7262, 1.4689, 1.755),
        (13.1802, 4.6167, 1.43875),  # 15
        (-7.6764, 0.6799, None),
        (5.192, 3.5392, 1.497),
        (31.9155, 0.4532, None),
        (1.762, 1.69, 1.7725),
        (1.609, 0.6, 1.51633),  # 20
        (INF, 0.19788, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7199938B2/table-7")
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

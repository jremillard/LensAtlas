"""US10884229B2/objective-2: microscope objective, 15 elements, 3 mm, NA 1.417. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.502

ROWS = [  # radius, thickness, index
    (7.9332, 3.1811, 1.738),  # 1
    (102.5151, 2.6773, None),
    (-16.2912, 0.5, 1.7725),
    (4.6559, 2.9026, None),
    (-3.3456, 2.6874, 1.83481),  # 5
    (-25.236, 3.4593, 1.56907),
    (-6.2864, 0.15, None),
    (-191.1484, 2.6156, 1.56907),
    (-11.1111, 0.15, None),
    (55.9822, 0.5, 1.63775),  # 10
    (7.5841, 7.1835, 1.43875),
    (-9.524, 0.5, 1.63775),
    (-38.7158, 0.15, None),
    (12.6497, 5.7755, 1.43875),
    (-14.9689, 0.5, 1.63775),  # 15
    (12.0808, 4.8814, 1.43875),
    (-33.4656, 0.15, None),
    (35.361, 3.4627, 1.56907),
    (-18.9987, 0.15, None),
    (13.9943, 1.7196, 1.56907),  # 20
    (33.5222, 0.15, None),
    (4.0679, 5.2716, 1.83481),
    (1.3089, 0.5525, 1.51633),
    (INF, 0.1804, 1.51495),
    (INF, 0.17, 1.52397),  # 25
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US10884229B2/objective-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))

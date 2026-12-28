"""US7158315B2/table-15: zoom lens, 17 elements, 71.4 to 294 mm, f/4.05 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d30
    1: (71.4, 4.05, 2.0, 28.49089, 48.78871),
    2: (134.9, 4.29, 33.4826, 17.7486, 52.492753),
    3: (294.0, 5.7, 46.17223, 0.31866, 81.790278),
}


def rows(d5, d12, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (381.8649, 3.2698, (1.51633, 64.14)),  # 1
        (-381.8649, 14.63133, None),
        (71.5714, 2.5, (1.761821, 26.52)),
        (49.9993, 8.2004, (1.496999, 81.54)),
        (-1251.096, d5, None),  # 5
        (-459.6483, 1.4, (1.772499, 49.6)),
        (73.4579, 2.3256, None),
        (-148.2025, 1.4, (1.772499, 49.6)),
        (30.9506, 4.0346, (1.84666, 23.78)),
        (507.9596, 2.1322, None),  # 10
        (-53.4502, 1.4, (1.772499, 49.6)),
        (745.1895, d12, None),
        (INF, 1.0, None),  # 13: stop
        (299.418, 2.5704, (1.740999, 52.64)),
        (-74.3861, 0.2, None),  # 15
        (58.6516, 5.0344, (1.496999, 81.54)),
        (-40.94, 1.4, (1.800999, 34.97)),
        (-586.8839, 0.2, None),
        (32.9311, 3.058, (1.603112, 60.64)),
        (86.6358, 8.702, None),  # 20
        (66.7204, 1.3, (1.84666, 23.78)),
        (34.9761, 4.3431, (1.48749, 70.23)),
        (-113.9382, 5.0, None),
        (249.3959, 3.6484, (1.805181, 25.42)),
        (-36.8058, 1.2, (1.804398, 39.58)),  # 25
        (39.1458, 10.9499, None),
        (57.2414, 2.6768, (1.688931, 31.07)),
        (-326.2393, 3.9442, None),
        (-22.0804, 1.2, (1.772499, 49.6)),
        (-37.9653, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7158315B2/table-15")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

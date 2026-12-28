"""US6501603B2/embodiment-4: microscope objective, 17 elements, 9.005 mm, NA 0.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 16.9294

ROWS = [  # radius, thickness, index
    (12.2264, 3.6452, 1.62004),  # 1
    (57.328, 2.7692, 1.51633),
    (8.7467, 5.5, None),
    (-9.6596, 1.5, 1.52944),
    (31.5209, 6.5186, 1.43875),  # 5
    (-11.4024, 0.15, None),
    (12.9282, 3.0, 1.497),
    (26.396, 0.2, None),
    (9.8547, 4.8455, 1.43875),
    (-96.0772, 1.5, 1.52944),  # 10
    (6.6718, 6.5, None),
    (-6.3851, 1.5, 1.6134),
    (INF, 8.0809, 1.497),
    (-10.3689, 0.15, None),
    (45.0735, 1.9, 1.52944),  # 15
    (13.0402, 8.8687, 1.43875),
    (-13.6959, 1.9, 1.52944),
    (-51.9571, 0.15, None),
    (18.5578, 7.0, 1.43875),
    (-16.3243, 1.9, 1.52944),  # 20
    (-45.4018, 0.15, None),
    (11.0264, 3.0, 1.497),
    (27.7022, 0.15, None),
    (6.4851, 5.6698, 1.755),
    (2.339, 1.65, 1.45853),  # 25
    (INF, 2.05, 1.333),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6501603B2/embodiment-4")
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


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

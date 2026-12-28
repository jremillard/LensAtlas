"""US9606333B2/example-8: microscope relay lens, 9 elements, NA 0.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10.33
OBJECT_DISTANCE = 64.61

ROWS = [  # radius, thickness, index
    (-577.5053, 5.0, 1.497),  # 1
    (-44.6177, 4.92, 1.65412),
    (-49.518, 77.0, None),
    (-17.3924, 16.54, 1.8061),
    (-26.3387, 0.5, None),  # 5
    (-305.9676, 10.12, 1.65412),
    (56.2914, 7.95, 1.43875),
    (-49.1772, 50.48, None),
    (INF, 19.52, None),
    (61.8189, 8.0, 1.43875),  # 10
    (-58.1592, 6.0, 1.6134),
    (-154.0789, 1.0, None),
    (55.4299, 10.0, 1.7859),
    (INF, 6.0, 1.741),
    (37.1094, 116.45, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9606333B2/example-8")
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


lens = build(ROWS, OBJECT_DISTANCE)
out = {}
out["m"] = abs(value(lens.paraxial.magnification()))
out["image"] = paraxial_focus(lens)
print(json.dumps(out))

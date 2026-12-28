"""US7199938B2/embodiment-6: microscope objective, 14 elements, 1.8 mm, NA 1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.076

ROWS = [  # radius, thickness, index
    (6.6332, 2.5037, 1.673),  # 1
    (-19.1455, 4.3439, 1.51633),
    (1.9011, 1.4279, None),
    (-2.6129, 1.0, 1.63775),
    (6.5137, 5.0271, 1.497),  # 5
    (-5.881, 1.1811, None),
    (-45.7638, 1.3244, 1.63775),
    (9.4148, 7.121, 1.497),
    (-8.2025, 0.43, None),
    (25.5869, 1.0025, 1.755),  # 10
    (7.3237, 4.2461, 1.43875),
    (-29.7704, 0.7, None),
    (9.4127, 4.6807, 1.43875),
    (-12.185, 1.2562, 1.755),
    (10.1831, 5.2135, 1.43875),  # 15
    (-9.0854, 0.9342, None),
    (5.1719, 3.8685, 1.497),
    (14.3487, 0.4937, None),
    (1.8319, 1.69, 1.7725),
    (2.3056, 0.6, 1.51633),  # 20
    (INF, 0.13, 1.51548),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7199938B2/embodiment-6")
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

"""US7889432B2/table-6: microscope objective, 15 elements, 5 mm, NA 1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11

ROWS = [  # radius, thickness, index
    (8.85307, 3.6, 1.762001),  # 1
    (71.05278, 1.4, 1.618),
    (6.2002, 4.79725, None),
    (-6.41029, 7.30023, 1.56384),
    (16.56623, 5.00015, 1.49782),  # 5
    (-9.25434, 0.14777, None),
    (-14.31749, 0.9001, 1.816),
    (29.13064, 6.00511, 1.433852),
    (-14.56569, 1.00238, None),
    (21.70892, 5.99963, 1.433852),  # 10
    (-12.5892, 0.99996, 1.816),
    (-40.50031, 0.1493, None),
    (22.00861, 7.2994, 1.43425),
    (-17.3481, 0.99973, 1.754999),
    (-33.27978, 0.14729, None),  # 15
    (16.53076, 7.99889, 1.49782),
    (-12.75164, 0.79925, 1.517417),
    (-225.81901, 0.14436, None),
    (6.49147, 3.2991, 1.5924),
    (9.03009, 0.16853, None),  # 20
    (4.37124, 3.6, 1.83481),
    (1.55, 0.8, 1.458504),
    (INF, 0.6, 1.33255),
    (INF, 0.17, 1.52439),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7889432B2/table-6")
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

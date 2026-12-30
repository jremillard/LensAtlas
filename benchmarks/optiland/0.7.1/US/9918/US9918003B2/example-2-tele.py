"""Camera lens, 6 elements, 15 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 5.20833

ASPHERES = {  # surface: K, A4, A6
    1: (-81.9456, -0.000531853, -7.42778e-06),
    2: (-90.0, 9.14133e-05, 1.43749e-05),
    3: (-10.8476, 0.00116459, -1.83197e-05),
    4: (0.972251, 0.000135326, 7.8117e-06),
    6: (-63.9115, 0.00215637, 1.053e-05),
    7: (-90.0, 0.00480467, 7.24665e-05),
    8: (-10.2518, 0.00660769, 0.000161089),
    9: (1.25753, -2.95145e-05, 0.000376702),
    10: (-1.25455, -0.00116553, 2.81324e-05),
    11: (-4.99122, 0.00163656, -0.000160913),
    12: (-0.581002, -0.00388415, 0.000165437),
    13: (1.22656, -0.00486561, 0.000116617),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (33.245, 1.3, 1.72916),  # 1
    (144.445, 1.95, None),
    (12.849, 1.4, 1.5924),
    (-9.797, 0.97, None),
    (INF, 0.2, None),  # 5
    (-13.239, 0.8, 1.80518),
    (60.932, 0.2, None),
    (5.788, 1.2, 1.64),
    (4.534, 1.35, None),
    (5.805, 1.8, 1.5924),  # 10
    (4.659, 1.28, None),
    (5.752, 1.0, 1.84666),
    (6.534, 4.54377, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9918003B2/example-2-tele")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=14.48)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

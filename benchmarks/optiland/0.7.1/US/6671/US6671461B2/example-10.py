"""Zoom viewfinder with a picture inside, 7 elements, 0.686 to 2.019 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (25.8585, 1.0, 3.2733),
    2: (12.8666, 9.331, 5.0026),
    3: (7.9, 20.305, 1.7063),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3019, -0.000103082, 1.18309e-06, -3.69689e-09),
    3: (-0.1784, -0.000131901, 1.62576e-07, -5.25998e-10),
    6: (-0.076, -7.29856e-05, -1.57784e-06, 2.8595e-08),
    8: (0.194, 3.47928e-05, 5.46298e-08, 1.4014e-09),
    12: (0.0, -0.000229965, -5.49255e-06, 0.0),
    15: (0.0, 0.000123613, 7.32239e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-35.4073, 1.3547, 1.58423),  # 1
        (15.7324, d2, None),
        (14.1173, 4.2036, 1.49241),
        (-19.7136, d4, None),
        (-21.3268, 1.0, 1.58423),  # 5
        (15.4585, d6, None),
        (47.9547, 14.7087, 1.52542),
        (-16.9222, 0.5, None),
        (40.5011, 39.7256, 1.52542),
        (-22.467, 4.0295, None),  # 10
        (INF, 7.6484, None),
        (-6.8411, 3.0616, 1.58423),
        (-9.5101, 1.9354, None),
        (16.4813, 5.2395, 1.497),
        (-12.4181, 15.7651, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-10")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["objective_2"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["objective_3"] = focal_length(build(table[0:10], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["fe"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))

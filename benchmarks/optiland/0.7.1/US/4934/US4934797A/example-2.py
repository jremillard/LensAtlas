"""Camera lens, 12 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d21
    1: (INF, 16.22, 149.650046),
    2: (972.732525, 5.01, 160.856185),
}

ASPHERES = {  # surface: K, A4
    14: (0.0, -8.22e-07),
}  # fmt: skip


def rows(d6, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (1158.002, 13.04, 1.6968),  # 1
        (-12118.576, 0.41, None),
        (284.413, 7.13, 1.8061),
        (88.912, 29.75, None),
        (679.762, 13.51, 1.7495),  # 5
        (-679.762, d6, None),
        (272.15, 5.3, 1.6968),
        (85.614, 28.32, None),
        (146.287, 40.75, 1.80518),
        (-529.806, 10.19, None),  # 10
        (-639.188, 10.19, 1.69895),
        (72.738, 35.32, 1.8061),
        (-115.808, 11.7, None),
        (-111.446, 0.41, 1.52),
        (-111.446, 8.15, 1.78472),  # 15
        (214.278, 12.91, None),
        (-267.373, 6.11, 1.80518),
        (433.485, 24.32, 1.7725),
        (-111.879, 0.41, None),
        (-268.509, 19.0, 1.6968),  # 20
        (-100.159, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4934797A/example-2")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))

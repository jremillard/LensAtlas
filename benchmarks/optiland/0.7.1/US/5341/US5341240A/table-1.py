"""Whole disposable endoscope with camera eyepiece, view turned by 25 degrees, 68 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 58
EPD = 0.14  # no value depends on it
DISTANCE = 10.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    6: (-1.026659, 0.00491, 0.00133746),
    7: (-1.026659, -0.00491, -0.00133746),
    17: (-1.317139, -2.69762e-05, 6.81709e-05),
    20: (-1.317139, 2.69762e-05, -6.81709e-05),
    29: (-1.317139, -2.69762e-05, 6.81709e-05),
    32: (-1.317139, 2.69762e-05, -6.81708e-05),
    41: (-1.317139, -2.69762e-05, 6.81709e-05),
    44: (-1.317139, 2.69762e-05, -6.81709e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.762, 1.744),  # 1
    (1.1765, 0.27, None),
    (INF, 4.953, 1.564),
    (INF, 0.127, None),
    (3.302, 2.286, 1.492),  # 5
    (-4.009124768, 0.356564, None),
    (4.009124768, 2.286, 1.492),
    (-3.302, 0.241087, None),
    (-7.12576, 1.651, 1.564),
    (4.94207, 1.674264, None),  # 10
    (INF, 1.016, None),
    (INF, 12.7, 1.66446),
    (INF, 0.254, None),
    (9.233, 1.778, 1.564),
    (4.33469, 0.0, 1.56),  # 15
    (4.33469, 2.286, 1.492),
    (-8.248239001, 0.254, None),
    (INF, 28.575, 1.66446),
    (INF, 0.254, None),
    (8.248239001, 2.286, 1.492),  # 20
    (-4.33469, 0.0, 1.56),
    (-4.33469, 1.778, 1.564),
    (-9.233, 0.254, None),
    (INF, 28.575, 1.66446),
    (INF, 0.254, None),  # 25
    (9.233, 1.778, 1.564),
    (4.33469, 0.0, 1.56),
    (4.33469, 2.286, 1.492),
    (-8.248239001, 0.254, None),
    (INF, 28.575, 1.66446),  # 30
    (INF, 0.254, None),
    (8.248239001, 2.286, 1.492),
    (-4.33469, 0.0, 1.56),
    (-4.33469, 1.778, 1.564),
    (-9.233, 0.254, None),  # 35
    (INF, 28.575, 1.66446),
    (INF, 0.254, None),
    (9.233, 1.778, 1.564),
    (4.33469, 0.0, 1.56),
    (4.33469, 2.286, 1.492),  # 40
    (-8.248239001, 0.254, None),
    (INF, 28.575, 1.66446),
    (INF, 0.254, None),
    (8.248239001, 2.286, 1.492),
    (-4.33469, 0.0, 1.56),  # 45
    (-4.33469, 1.778, 1.564),
    (-9.233, 0.254, None),
    (INF, 6.35, 1.66446),
    (INF, 0.0, None),
    (INF, 1.0, 1.5168),  # 50
    (INF, 0.254, None),
    (INF, 1.0, 1.5168),
    (INF, 3.253251, None),
    (INF, 2.54, None),
    (INF, 2.032, 1.58913),  # 55
    (6.57332, 2.680977, 1.59551),
    (-14.12584, 22.223063, None),
    (INF, 0.0, None),
    (9.82357, 4.572, 1.62041),
    (-3.81, 2.032, 1.744),  # 60
    (INF, 3.623418, None),
    (8.60409, 3.81, 1.58913),
    (-8.60409, 3.621807, None),
    (-2.90783, 2.032, 1.78472),
    (INF, 12.7, None),  # 65
    (INF, 2.0, 1.4585),
    (INF, 2.35, 1.5168),
    (INF, 1.5, 1.4585),  # 68
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5341240A/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))

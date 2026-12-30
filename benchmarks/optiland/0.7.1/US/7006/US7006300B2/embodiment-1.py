"""Zoom lens, 6 elements, 1 to 3.45 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.367, 0.533, 0.149),
    2: (0.035, 2.763, 0.149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.161, 0.1934, -0.4855, 8.441, -17.73),
    7: (-0.00207, 0.7847, -1.026, 27.4, -57.97),
    11: (-5.34e-05, -0.3222, 0.9232, -1.141, 0.7107),
    12: (7.36e-05, -0.2215, 0.7558, -0.8862, 0.5572),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (9.7436, 0.1488, 1.8083),  # 1
        (1.0067, 0.4043, None),
        (1.1541, 0.1826, 1.845),
        (1.4246, d4, None),
        (INF, 0.0233, None),  # 5
        (0.768, 0.5226, 1.5084),
        (-11.7732, 0.0233, None),
        (1.518, 0.4144, 1.842),
        (-0.8656, 0.265, 1.8103),
        (0.7471, d10, None),  # 10
        (2.2452, 0.3258, 1.5084),
        (-1.9751, 0.2051, None),
        (INF, 0.1026, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7006300B2/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))

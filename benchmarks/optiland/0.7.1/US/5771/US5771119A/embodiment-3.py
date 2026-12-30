"""Zoom viewfinder, angular magnification 0.38 to 1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (2.427, 15.851, 4.784),
    2: (6.976, 9.768, 6.312),
    3: (5.265, 2.0, 15.801),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1259317024, 0.0001858315927066, -1.176991788014e-06, 1.886002009861e-08, -2.447207585676e-10),
    4: (-2.870085435, -0.0002833107450246, -1.400536083201e-05, 1.684781521962e-06, -4.876036237906e-08),
    5: (-19.84507564, 0.0006639650285635, -3.759975800986e-05, 1.276614221524e-06, -1.946339968041e-08),
    12: (-6.890823958, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 2.64, 1.49176),  # 1
        (-13.966, d2, None),
        (-10.468, 1.0, 1.49176),
        (9.441, d4, None),
        (13.057, 3.5, 1.49176),  # 5
        (-10.842, d6, None),
        (INF, 11.0, None),
        (14.643, 4.5, 1.49176),
        (INF, 4.8, None),
        (INF, 25.4, 1.49176),  # 10
        (INF, 2.45, None),
        (25.849, 2.85, 1.49176),
        (-23.123, 17.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5771119A/embodiment-3")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))

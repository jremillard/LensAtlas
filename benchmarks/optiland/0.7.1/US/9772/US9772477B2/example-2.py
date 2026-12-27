"""US9772477B2/example-2: zoom lens, 12 elements, 1 to 1.2 mm, f/1.51 to 1.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d20, d24
    1: (1.0, 1.51, 0.3495, 0.8367, 0.0515, 0.0221, -0.01082),
    2: (1.13, 1.62, 0.1666, 0.6828, 0.2428, 0.1676, -0.01389),
    3: (1.2, 1.71, 0.0865, 0.5884, 0.3438, 0.2411, -0.015744),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    5: (276.66105, 2.9447957e-16, 9.1188312e-02, -9.4291604e-02, -1.0705278e+00, 6.7094318e+00, -1.5104313e+01, 1.0153414e+01, -8.1180801e-01, 4.2626119e+01, -9.5946562e+01, 1.320265e+01, 1.3383724e+02, -1.298687e+02, 3.5608836e+01),
    6: (10130.004, -3.5348924e-15, 6.9008353e-02, -6.9166663e-01, 2.1181584e+00, 7.5413885e-02, -2.0689618e+01, 6.560371e+01, -1.064398e+02, 1.1014419e+02, -6.9851718e+01, -2.0521907e+01, 1.1167891e+02, -1.0525177e+02, 3.3532812e+01),
    14: (0.0, 0.0, -1.5631807e+00, 0.0, 4.1149346e+00, 0.0, -1.2564298e+01, 0.0, 1.8119574e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, -1.6758674e+00, 0.0, 4.4512239e+00, 0.0, -1.6062898e+01, 0.0, 2.2510012e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (2.3234, 0.0783, (1.62041, 60.29)),  # 1: stop
        (0.9509, 0.4251, None),
        (-8.0013, 0.0661, (1.59282, 68.62)),
        (2.0865, 0.2193, None),
        (-147.9776, 0.1959, (1.491, 57.58)),  # 5
        (-83.8006, d6, None),
        (3.7956, 0.2235, (1.8061, 33.27)),
        (-6.6926, 0.0098, None),
        (2.4936, 0.4451, (1.834, 37.16)),
        (-1.6086, 0.0686, (1.80518, 25.42)),  # 10
        (36.6507, d11, None),
        (1.8733, 0.1467, (1.48749, 70.24)),
        (-14.9314, d13, None),
        (1.4478, 0.0637, (1.68893, 31.08)),
        (0.7004, 0.3103, None),  # 15
        (-0.7713, 0.0543, (1.72825, 28.46)),
        (3.5202, 0.329, (1.497, 81.61)),
        (-1.0437, 0.0098, None),
        (103.214, 0.3004, (1.7725, 49.6)),
        (-1.3762, d20, None),  # 20
        (4.7994, 0.2084, (1.816, 46.62)),
        (-4.168, 0.3967, None),
        (INF, 1.4109, (1.51633, 64.14)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9772477B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))

"""Zoom lens, 6 elements, 36 to 77.6 mm, f/3.9 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (26.37479, 46.70581),
    2: (13.1213, 57.059804),
    3: (0.99992, 77.47198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.3649e-06, 9.1917e-09, -1.0967e-10, 1.2836e-14),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (86.9095, 1.6, 1.772789),  # 1
        (18.6783, 7.6, None),
        (23.4846, 2.5, 1.860741),
        (30.8545, d4, None),
        (26.7679, 3.25, 1.58913),  # 5
        (-89.6578, 1.5, None),
        (19.2836, 5.2, 1.5168),
        (155.2722, 0.75, None),
        (-53.3715, 3.4, 1.7552),
        (17.9215, 2.1, None),  # 10
        (-342.3326, 2.45, 1.68893),
        (-26.3265, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5452134A/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

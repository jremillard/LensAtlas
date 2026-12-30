"""Zoom lens, 12 elements, 28.8 to 82 mm, f/4.1 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d20, d24
    1: (3.4, 10.712, 3.65, 28.945661),
    2: (13.522, 4.278, 1.55, 42.478419),
    3: (22.329, 1.0, 0.75, 51.554453),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    23: (0.0, -0.00010399, -8.3377e-08, -1.7037e-08, 4.0368e-10, -3.5927e-12),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (111.49, 2.0, 1.84666),  # 1
        (49.0, 6.6, 1.5168),
        (-253.588, 0.1, None),
        (31.982, 2.723, 1.72),
        (52.641, d5, None),  # 5
        (52.641, 1.1, 1.805),
        (11.955, 3.886, None),
        (-59.054, 1.1, 1.805),
        (58.808, 0.1, None),
        (21.363, 2.569, 1.8335),  # 10
        (318.494, 1.583, None),
        (-16.476, 1.0, 1.48749),
        (-40.87, d13, None),
        (INF, 0.8, None),
        (22.211, 2.673, 1.781),  # 15
        (-121.973, 0.1, None),
        (54.427, 3.894, 1.48749),
        (-16.631, 0.55, None),
        (-13.916, 1.404, 1.80518),
        (-54.389, d20, None),  # 20
        (43.817, 3.633, 1.58913),
        (-17.679, 3.192, None),
        (-24.378, 1.4, 1.7725),
        (48.189, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815321A/embodiment-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

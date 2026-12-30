"""Zoom lens, 11 elements, 36 to 150 mm, f/4.6 to 11.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d22
    1: (0.54, 13.27, 7.35238),
    2: (5.12, 7.88, 22.295925),
    3: (13.39, 0.91, 77.434809),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 1.68502e-05, 1.90134e-07, -2.70365e-09, 1.91024e-11),
}  # fmt: skip


def rows(d4, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-21.392, 0.9, 1.84666),  # 1
        (-30.521, 0.12, None),
        (37.279, 2.7, 1.51633),
        (-34.218, d4, None),
        (-27.759, 1.0, 1.772499),  # 5
        (84.016, 0.91, None),
        (244.663, 1.68, 1.805181),
        (-27.145, 0.5, None),
        (INF, 4.7, None),
        (-12.534, 0.8, 1.834),  # 10
        (-24.703, 1.43, None),
        (-56.2, 2.91, 1.48749),
        (-16.804, 0.22, None),
        (44.864, 0.9, 1.84666),
        (21.162, 3.8, 1.583126),  # 15
        (-20.758, d16, None),
        (-41.439, 2.8, 1.84666),
        (-19.755, 0.51, None),
        (-21.703, 1.3, 1.772499),
        (878.446, 3.71, None),  # 20
        (-20.367, 1.45, 1.772499),
        (-229.101, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6661584B2/example-6")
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

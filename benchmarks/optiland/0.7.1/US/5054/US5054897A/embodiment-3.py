"""Video lens, 8 elements, 8.5 to 19 mm, f/2 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.43  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (20.565, 7.919, 0.9964767),
    2: (9.31, 11.51, 0.9973723),
    3: (1.783, 16.878, 0.9989616),
}

ASPHERES = {  # surface: K, A4, A6
    3: (-8.2036, 7.1475e-06, 3.0085e-09),
    6: (290.833, 1.507e-06, -2.888e-07),
    11: (0.19656, 6.9726e-06, -1.0028e-07),
    12: (0.25215, -8.6296e-07, 1.1354e-07),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (15.804, 1.2, 1.834),  # 1
        (7.516, 2.36, None),
        (-28.101, 1.7, 1.49154),
        (14.729, 0.88, None),
        (14.479, 2.5, 1.585),  # 5
        (-117.124, d6, None),
        (INF, 1.5, None),
        (46.328, 2.1, 1.62041),
        (-30.848, 0.2, None),
        (8.912, 5.1, 1.49154),  # 10
        (-25.95, 0.45, None),
        (-17.645, 3.14, 1.585),
        (6.927, 1.67, None),
        (13.147, 2.7, 1.51823),
        (-18.399, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5054897A/embodiment-3")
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

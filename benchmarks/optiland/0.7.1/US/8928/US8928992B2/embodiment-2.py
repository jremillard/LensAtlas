"""Zoom lens, 24 elements, 20 to 80 mm, f/3.49 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 31
EPD = 1.0  # no value depends on it

POSITIONS = {  # d18, d25, d30
    1: (0.9, 29.74, 15.38),
    2: (23.99, 20.73, 1.3),
    3: (36.0, 1.91, 8.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.89702e-07, 2.32971e-10, -1.16421e-13, 7.10643e-17, -1.3643e-20),
}  # fmt: skip


def rows(d18, d25, d30):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (95.37749, 2.85, 1.772499),  # 1
        (35.58322, 21.12332, None),
        (-135.55338, 2.0, 1.603001),
        (86.76814, 7.91957, None),
        (77.77528, 5.06125, 1.92286),  # 5
        (178.75533, 3.55444, None),
        (307.0521, 8.69965, 1.48749),
        (-87.42857, 2.0, 1.603001),
        (-106.94506, 9.83103, None),
        (122.87201, 5.66234, 1.522494),  # 10
        (-630.82928, 0.2, None),
        (-945.44474, 2.0, 1.85478),
        (49.13627, 11.6595, 1.496999),
        (-182.04012, 0.2, None),
        (143.91871, 5.5, 1.522494),  # 15
        (-278.41578, 0.2, None),
        (90.69667, 6.85513, 1.772499),
        (-215.7482, d18, None),
        (-668.92717, 1.2, 1.58913),
        (25.85428, 3.81622, None),  # 20
        (-94.64299, 1.2, 1.51633),
        (22.27025, 3.79165, 1.755199),
        (199.79852, 2.20808, None),
        (-36.14348, 1.2, 1.58913),
        (121.4155, d25, None),  # 25
        (101.78909, 3.31668, 1.58913),
        (-51.98522, 0.2, None),
        (70.23678, 4.07065, 1.496999),
        (-36.15321, 1.4, 1.834),
        (742.15054, d30, None),  # 30
        (INF, 16.62219, None),
        (47.45502, 6.79705, 1.496999),
        (-55.09592, 1.99705, None),
        (-70.45188, 3.85892, 1.92286),
        (-32.00287, 1.2, 1.90366),  # 35
        (-241.42356, 19.7063, None),
        (-66.18822, 5.23555, 1.51633),
        (-57.17387, 3.00014, None),
        (161.97187, 6.34333, 1.496999),
        (-25.51947, 1.2, 2.001),  # 40
        (-64.17764, 0.19825, None),
        (58.74862, 2.72778, 1.496999),
        (154.59405, 43.74, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8928992B2/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

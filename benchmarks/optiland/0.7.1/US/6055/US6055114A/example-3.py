"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d28, d30
    1: (1.5, 5.8385, 50.3627, 35.6896, 3.0657, 37.999167),
    2: (23.687, 7.3082, 22.567, 13.1134, 4.3377, 59.303378),
    3: (40.9809, 8.3922, 9.4694, 4.6612, 4.8016, 67.291519),
    4: (46.9308, 11.7638, 1.75, 1.4, 4.3599, 70.993853),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.4504, 9.6024e-07, -7.9377e-10, 7.8654e-13, -8.1659e-16),
    21: (0.6361, -4.1469e-06, -2.5884e-09, 5.3038e-13, -8.1659e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (176.1773, 1.5, 1.84666),  # 1
        (81.5336, 1.0, None),
        (80.8687, 10.5, 1.62041),
        (-557.5412, 0.1, None),
        (68.7958, 6.45, 1.6968),  # 5
        (199.5057, d6, None),
        (637.6892, 1.2, 1.81474),
        (31.2514, 7.95, None),
        (-144.5846, 0.9, 1.835),
        (48.1839, 5.3, 1.84666),  # 10
        (-163.1988, d11, None),
        (-49.7238, 1.0, 1.6228),
        (48.0796, 3.3, 1.84666),
        (161.055, d14, None),
        (INF, 0.7, None),  # 15
        (68.3778, 4.0, 1.49782),
        (-427.0582, 0.1, None),
        (77.6111, 6.95, 1.49782),
        (-52.13, 1.0, 1.835),
        (-232.343, d20, None),  # 20
        (61.606, 4.5, 1.6516),
        (-243.749, 7.7, None),
        (65.9685, 12.0, 1.49782),
        (-42.5379, 0.1, None),
        (-156.0129, 1.0, 1.8061),  # 25
        (30.7964, 5.0, None),
        (110.4314, 4.55, 1.7495),
        (-72.1558, d28, None),
        (-38.2808, 1.0, 1.835),
        (-62.4862, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6055114A/example-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))

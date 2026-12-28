"""US7529035B2/example-1: zoom lens, 8 elements, 5 to 13.74 mm, f/3.55 to 6.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d4, d8, d16, d20
    1: (5, 3.55, 1.025, 5.313, 0.715, 0.498),
    2: (8.74, 5.14, 2.462, 1.599, 2.992, 0.497),
    3: (13.74, 6.98, 1.025, 0.4, 5.627, 0.497),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    5: (0.0, 2.2366454e-05, -2.6922616e-05, 9.6549515e-06, -8.7532631e-07, 0.0, 0.0),
    10: (0.0, -0.0054674344, -0.0022822274, 0.00039814022, -0.00033631805, 0.0, 0.0),
    11: (0.0, -0.015494243, 0.0047796762, -0.0017300419, 0.00010922749, 0.0, 0.0),
    12: (0.0, -0.042224735, 0.017850083, -0.0021172455, 0.000315925, 0.0, 0.0),
    13: (0.0, -0.026197753, 0.021131043, -0.0040775413, 0.0018781265, 0.0, 0.0),
    15: (0.0, -0.058895103, 0.009617658, 0.0040498591, -0.00086990107, 0.0, 0.0),
    16: (0.0, -0.044606249, 0.013271668, -0.001032875, 3.6356018e-05, 0.0, 0.0),
    17: (0.0, -0.007705113, 0.00153168, 6.5919947e-05, -2.7466513e-05, 0.0, 0.0),
    18: (0.0, -0.0042960861, 0.0060861974, -0.0015159029, 0.0002805052, -2.9982584e-05, 1.3218726e-06),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (1000, 0.5, (1.883, 40.8)),  # 1
        (16.961, 0.569, None),
        (INF, 4.88, (1.90366, 31.32)),
        (INF, d4, None),
        (-6.483, 0.5, (1.7725, 49.36)),  # 5
        (25.361, 0.01, (1.514, 42.83)),
        (25.361, 0.844, (1.90366, 31.32)),
        (-17.396, d8, None),
        (INF, 0.0, None),  # 9: stop
        (2.529, 1.394, (1.51835, 70.3)),  # 10
        (-7.029, 0.509, None),
        (39.27, 0.7, (1.6355, 23.89)),
        (5.349, 0.452, None),
        (INF, 2.192, None),
        (-5.58, 0.7, (1.53048, 55.72)),  # 15
        (8.187, d16, None),
        (-5.217, 1.26, (1.6028, 28.3)),
        (-3.004, 0.2, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7529035B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

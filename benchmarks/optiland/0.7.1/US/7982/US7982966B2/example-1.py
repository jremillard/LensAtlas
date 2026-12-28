"""US7982966B2/example-1: zoom lens, 12 elements, 4.76 to 13.6 mm, f/3.39 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d13, d19, d24, d28
    1: (4.76, 3.39, 1.2108, 6.4865, 5.9585, 5.1473, 0.606631),
    2: (10.895, 4.5, 5.8514, 1.846, 2.3201, 8.7857, 0.609605),
    3: (13.6, 5.1, 6.6474, 1.05, 1.1, 10.0058, 0.61163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-5.2112, 6.3347e-05, -1.3742e-06, 2.0994e-08, -2.1938e-10),
    10: (-10.0, 1.8903e-03, -7.0975e-05, 2.634e-06, 3.383e-08),
    14: (-0.7028, 1.1297e-04, 1.9446e-05, 6.7916e-07, -1.0642e-08),
    21: (1.5363, 6.8503e-04, -7.8123e-07, 1.0665e-06, -4.1646e-08),
}  # fmt: skip


def rows(d8, d13, d19, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (18.5837, 0.8, (1.94594, 17.98)),  # 1
        (9.2523, 1.95, None),
        (21.1675, 0.8, (1.94594, 17.98)),
        (12.1051, 1.95, None),
        (INF, 10.0, (1.883, 40.76)),  # 5
        (INF, 0.3, None),
        (16.6856, 2.59, (1.77377, 47.17)),
        (-17.486, d8, None),
        (120.1506, 0.8, (1.85135, 40.1)),
        (8.6224, 1.45, None),  # 10
        (-11.4881, 0.8, (1.816, 46.62)),
        (8.5611, 1.31, (1.94594, 17.98)),
        (-462.6937, d13, None),
        (6.254, 1.52, (1.58913, 61.25)),
        (-23.4186, 0.5, None),  # 15
        (INF, 0.5, None),  # 16: stop
        (16.9167, 1.87, (1.6516, 58.55)),
        (-3.8752, 0.8, (1.83481, 42.71)),
        (9.4841, d19, None),
        (11.5818, 2.15, (1.60602, 57.44)),  # 20
        (-10.2025, 0.2, None),
        (5.6247, 2.05, (1.497, 81.54)),
        (36.4651, 0.8, (1.92286, 20.88)),
        (5.3918, d24, None),
        (INF, 0.55, (1.54437, 70.51)),  # 25
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7982966B2/example-1")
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

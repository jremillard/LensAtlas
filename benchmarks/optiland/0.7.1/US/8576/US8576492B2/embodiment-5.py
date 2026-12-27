"""US8576492B2/embodiment-5: zoom lens, 14 elements, 4.45 to 49.086 mm, f/3.44 to 6.14. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.45, 3.44052, 43.9176, 0.3, 16.7821, 2.671, 3.3714, 0.490748),
    2: (15.0214, 4.8331, None, 8.215, 5.2667, 8.4157, 2.7502, 0.501911),
    3: (49.0864, 6.13613, None, 17.49, 0.884, 11.0757, 4.6374, 0.458657),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    7: (0.0, -3.18533e-04, 3.55924e-05, -1.01356e-06, 9.22264e-09, 0.0, 0.0, 0.0),
    8: (0.0, -5.37324e-04, -2.34009e-05, 1.04166e-05, -9.38688e-07, 4.07741e-08, 1.5754e-11, -3.87512e-11),
    14: (0.0, -6.22701e-04, -5.86876e-06, -4.35896e-06, 5.04985e-07, -3.59114e-08, 0.0, 0.0),
    15: (0.0, 2.35682e-04, -9.86043e-06, -1.51818e-06, 8.50833e-08, -1.43231e-08, 0.0, 0.0),
    24: (0.0, 6.44821e-05, 2.92458e-06, -2.26083e-06, 8.03181e-08, -1.32337e-09, 0.0, 0.0),
    25: (0.0, 4.83691e-04, -3.72234e-05, -1.14449e-06, 3.63588e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (29.5056, 0.75, (1.84666, 23.8)),  # 1
        (20.3002, 0.01, (1.56732, 42.8)),
        (20.3002, 2.2895, (1.497, 81.6)),
        (162.761, 0.15, None),
        (20.7155, 1.6235, (1.618, 63.4)),  # 5
        (79.6074, d6, None),
        (90.1247, 0.3, (1.8047, 41)),
        (5.011, 3.457, None),
        (-8.0588, 0.3, (1.7725, 49.6)),
        (-85.8826, 0.3357, None),  # 10
        (31.5291, 1.0895, (1.94595, 18)),
        (-31.5291, d12, None),
        (INF, 0.3, None),  # 13: stop
        (5.7108, 1.99, (1.58332, 59.1)),
        (-17.526, 0.7001, None),  # 15
        (8.4261, 1.2609, (1.5168, 64.2)),
        (-71.9027, 0.01, (1.56732, 42.8)),
        (-71.9027, 0.3, (1.90366, 31.3)),
        (4.6885, 0.3531, None),
        (7.7965, 1.2528, (1.5431, 56)),  # 20
        (-21.7003, d21, None),
        (48.8855, 0.3, (1.83481, 42.7)),
        (8.0819, d23, None),
        (8.0343, 2.135, (1.5431, 56)),
        (-166.6667, 2.7367, None),  # 25
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8576492B2/embodiment-5")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

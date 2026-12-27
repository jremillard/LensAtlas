"""US11988821B2/example-8: zoom lens, 28 elements, 19.699 to 44.933 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, d19, d27, d30, d36
    1: (19.699, 2.75, 1.493, 11.473, 19.75, 17.763),
    2: (44.933, 2.75, 45.505, 1.475, 1.49, 2.009),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 6.1717302e-06, -6.0176978e-09, 5.3797093e-12, 9.1753675e-16, -1.044627e-17, 1.4815198e-20, -1.0514585e-23, 3.8801605e-27, -5.9144123e-31),
    3: (0.0, -4.5297258e-06, 2.5590904e-09, -4.5622554e-12, 2.2641762e-14, -1.0240072e-16, 2.6518865e-19, -3.7843038e-22, 2.792215e-25, -8.3281136e-29),
    12: (0.0, -1.4773137e-07, -6.4157731e-10, 7.815352e-12, -4.0036728e-14, 1.1406218e-16, -1.9281326e-19, 1.9055601e-22, -1.0115771e-25, 2.21281e-29),
    49: (0.0, 2.8038815e-06, -6.9766557e-10, 1.5634384e-11, -2.1610882e-13, 1.739712e-15, -7.9137992e-18, 2.1027883e-20, -3.0651401e-23, 1.9462228e-26),
}  # fmt: skip


def rows(d19, d27, d30, d36):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (204.0021, 2.5, (1.8061, 33.27)),  # 1
        (31.87667, 16.271, None),
        (74.21752, 2.0, (1.90366, 31.31)),
        (41.1982, 16.572, None),
        (-54.38184, 1.4, (1.497, 81.54)),  # 5
        (-266.75532, 0.121, None),
        (101.90182, 5.407, (1.6727, 32.1)),
        (-490.47737, 3.228, None),
        (-811.11866, 1.5, (1.84666, 23.78)),
        (379.62876, 2.79, None),  # 10
        (-233.32733, 5.648, (1.51633, 64.14)),
        (-71.04886, 9.505, None),
        (91.57991, 5.269, (1.48749, 70.24)),
        (1217.72414, 3.383, None),
        (118.50126, 1.4, (1.762, 40.1)),  # 15
        (49.9254, 13.714, (1.437, 95.1)),
        (-83.72652, 0.12, None),
        (125.49568, 5.685, (1.53775, 74.7)),
        (-181.22727, d19, None),
        (62.50589, 0.8, (1.883, 40.76)),  # 20
        (27.39909, 6.033, None),
        (-282.16491, 1.221, (1.437, 95.1)),
        (28.33514, 5.1, (1.85025, 30.05)),
        (149.81816, 3.448, None),
        (-46.72429, 1.67, (1.69895, 30.13)),  # 25
        (-38.25946, 0.81, (1.6956, 59.05)),
        (350.72809, d27, None),
        (303.59885, 4.986, (1.7725, 49.6)),
        (-43.88434, 0.81, (1.6398, 34.47)),
        (-8259.2074, d30, None),  # 30
        (INF, 1.546, None),  # 31: stop
        (153.36507, 2.99, (1.84666, 23.78)),
        (-172.92267, 0.12, None),
        (41.22921, 8.769, (1.48749, 70.24)),
        (-55.56716, 0.8, (1.8, 29.84)),  # 35
        (79.9919, d36, None),
        (91.91513, 7.695, (1.84666, 23.78)),
        (-61.81916, 1.001, (1.8515, 40.78)),
        (-119.07696, 2.001, None),
        (46.97597, 1.0, (1.8485, 43.79)),  # 40
        (24.55688, 13.884, (1.437, 95.1)),
        (-50.04519, 0.121, None),
        (-102.83525, 7.312, (1.56883, 56.04)),
        (-24.78387, 1.0, (2.00069, 25.46)),
        (77.99877, 0.212, None),  # 45
        (53.45927, 11.488, (1.53775, 74.7)),
        (-31.55306, 3.089, None),
        (-54.43544, 1.0, (1.8061, 40.93)),
        (-168.07479, 2.0, None),
        (INF, 3.62, (1.5168, 64.2)),  # 50
        (INF, 37.356, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11988821B2/example-8")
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

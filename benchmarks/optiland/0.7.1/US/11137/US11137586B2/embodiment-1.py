"""US11137586B2/embodiment-1: zoom lens, 29 elements, 8.5 to 1020 mm, f/1.75 to 5.3. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d12, d19, d25, d30
    1: (8.5, 1.75, 32.91, 3.47, 289.33, 4.21, 2.99),
    2: (100.0, 1.75, 3.15, 154.53, 96.93, 10.31, 38.24),
    3: (1020.0, 5.3, 0.31, 194.08, 2.0, 4.5, 99.42),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (1.99852, 2.74335e-07, 1.15677e-06, 9.95673e-08, -2.75064e-08, 4.02226e-09, -3.06848e-10, 6.12079e-12, 9.10515e-13, -8.52506e-14, 3.28486e-15, -6.85632e-17, 1.35261e-18, -3.84859e-20, 5.544e-22),
    21: (12.1093, -2.90901e-08, 2.82183e-07, 1.58196e-09, -5.59441e-11, 1.1062e-12, -2.00796e-14, -1.5073e-15, 9.78964e-17, 5.86871e-20, -6.30815e-20, 1.04584e-22, 1.70834e-23, 1.44467e-25, -4.73901e-27),
    30: (-223.4, 1.70768e-07, 2.77687e-07, -5.73181e-09, 4.69555e-10, -1.3623e-11, 1.39733e-13, 7.92918e-15, -2.98156e-16, -8.14405e-18, 4.58582e-19, 2.06016e-21, -2.25443e-22, -8.57551e-25, 5.80568e-26),
}  # fmt: skip


def rows(d12, d19, d25, d30):
    """Surfaces 1 to 56: radius, thickness, (index, Abbe number)."""
    return [
        (-2942.18811, 6.0, (1.83481, 42.74)),  # 1
        (335.45859, 1.8, None),
        (335.06633, 23.70767, (1.43387, 95.1)),
        (-1057.92901, 0.2, None),
        (525.29863, 14.68252, (1.43387, 95.1)),  # 5
        (-2449.90453, 25.25075, None),
        (377.04224, 20.53079, (1.43387, 95.1)),
        (-1365.49684, 0.25, None),
        (306.95406, 16.1562, (1.43387, 95.1)),
        (1716.23164, 1.49946, None),  # 10
        (188.24393, 16.19337, (1.43875, 94.66)),
        (408.07756, d12, None),
        (-532.82374, 2.2, (2.0033, 28.27)),
        (38.13165, 11.72245, None),
        (-44.54614, 1.45, (1.743198, 49.34)),  # 15
        (72.56546, 9.77415, (1.89286, 20.36)),
        (-46.48441, 1.62858, None),
        (-41.75805, 2.0, (1.882997, 40.76)),
        (-152.60813, d19, None),
        (152.33559, 11.4926, (1.729157, 54.68)),  # 20
        (-265.7145, 6.6191, None),
        (139.88768, 13.50202, (1.43875, 94.66)),
        (-246.30392, 0.49825, None),
        (264.0941, 2.6, (1.85478, 24.8)),
        (97.10593, d25, None),  # 25
        (86.50601, 15.38886, (1.496999, 81.54)),
        (-236.96933, 0.5, None),
        (415.87662, 2.5, (1.805181, 25.42)),
        (139.36202, 7.84908, (1.603112, 60.64)),
        (-764.20052, d30, None),  # 30
        (INF, 5.45833, None),  # 31: stop
        (-100.58829, 1.4, (1.882997, 40.76)),
        (50.28488, 1.36347, None),
        (40.81657, 3.59528, (1.92286, 18.9)),
        (96.04198, 4.18687, None),  # 35
        (-79.86582, 1.7, (1.804, 46.53)),
        (-114.43939, 7.69473, None),
        (447.23261, 1.5, (1.804, 46.53)),
        (36.26082, 4.29014, (1.84666, 23.87)),
        (154.67305, 4.70815, None),  # 40
        (-40.89612, 1.5, (1.8919, 37.13)),
        (100.53116, 8.12196, (1.51633, 64.14)),
        (-29.81855, 12.96157, None),
        (95.10916, 5.83122, (1.517417, 52.43)),
        (-65.82347, 1.39999, None),  # 45
        (-142.70016, 1.5, (1.882997, 40.76)),
        (37.95063, 7.64407, (1.48749, 70.23)),
        (-86.0978, 0.2, None),
        (111.79843, 7.62511, (1.517417, 52.43)),
        (-35.37773, 1.5, (1.882997, 40.76)),  # 50
        (-107.94732, 0.2, None),
        (90.09429, 7.67048, (1.539956, 59.46)),
        (-53.74072, 10.0, None),
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.51633, 64.15)),  # 55
        (INF, 13.3, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11137586B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

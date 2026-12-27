"""US11988821B2/example-4: zoom lens, 28 elements, 19.7 to 44.935 mm, f/2.75 to 2.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, d18, d27, d29, d35
    1: (19.7, 2.75, 1.0, 9.536, 21.607, 23.869),
    2: (44.935, 2.77, 49.187, 1.372, 1.597, 3.856),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 1.1713826e-05, -1.8252967e-08, 3.0617721e-11, -4.0274352e-14, 3.8933298e-17, -2.5956461e-20, 1.1304742e-23, -2.9175422e-27, 3.4917329e-31),
    3: (0.0, -1.0318995e-05, 4.2167987e-09, -7.8467627e-13, -2.226746e-14, 8.759209e-17, -1.9182453e-19, 2.4833873e-22, -1.7593595e-25, 5.2235596e-29),
    13: (0.0, 9.9272069e-07, -1.3394921e-09, 1.0203532e-11, -4.2811471e-14, 1.1413703e-16, -1.9413381e-19, 2.0254627e-22, -1.1762974e-25, 2.9021507e-29),
    31: (0.0, -2.9456156e-07, -2.8151784e-09, 3.9909586e-11, -3.0538747e-13, 1.3238478e-15, -2.8131347e-18, 8.6426203e-22, 6.8820271e-24, -8.6435985e-27),
}  # fmt: skip


def rows(d18, d27, d29, d35):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 2.4, (1.801, 34.97)),  # 1
        (37.31368, 10.16, None),
        (38.63752, 1.8, (1.90366, 31.31)),
        (31.89233, 13.849, None),
        (-1769.58122, 1.65, (1.90366, 31.31)),  # 5
        (77.76712, 9.103, None),
        (-58.81333, 1.66, (1.48749, 70.24)),
        (108.40319, 5.826, (1.80518, 25.46)),
        (-340.96933, 0.119, None),
        (183.24194, 6.639, (1.738, 32.33)),  # 10
        (-129.88581, 1.695, None),
        (994.64117, 5.258, (1.437, 95.1)),
        (-97.77198, 13.098, None),
        (148.50469, 1.74, (1.84666, 23.78)),
        (62.32448, 13.106, (1.437, 95.1)),  # 15
        (-76.24482, 1.839, None),
        (1747.0567, 6.784, (1.53775, 74.7)),
        (-70.15978, d18, None),
        (96.13592, 1.0, (1.59282, 68.62)),
        (29.53525, 5.14, None),  # 20
        (-790.66855, 1.0, (1.72916, 54.68)),
        (69.50908, 0.131, None),
        (41.79454, 5.555, (1.72825, 28.46)),
        (-137.3762, 1.0, (1.72916, 54.68)),
        (497.31212, 2.583, None),  # 25
        (-52.77684, 1.0, (1.91082, 35.25)),
        (897.15916, d27, None),
        (279.31159, 3.177, (1.497, 81.54)),
        (-98.17226, d29, None),
        (INF, 1.2, None),  # 30: stop
        (74.96495, 6.216, (1.72047, 34.71)),
        (-61.62483, 1.422, None),
        (-73.50573, 4.417, (1.51633, 64.14)),
        (-32.44753, 1.2, (1.804, 46.53)),
        (-370.67464, d35, None),  # 35
        (1003.6568, 3.987, (1.59282, 68.62)),
        (-79.00221, 0.305, None),
        (48.4688, 1.27, (1.5927, 35.31)),
        (37.88508, 9.404, (1.497, 81.54)),
        (-87.88423, 0.902, None),  # 40
        (69.79296, 7.005, (1.53775, 74.7)),
        (-55.46704, 1.17, (1.95375, 32.32)),
        (39.9728, 2.157, None),
        (62.23346, 8.925, (1.497, 81.54)),
        (-31.82701, 1.0, (1.717, 47.93)),  # 45
        (-135.3886, 0.985, None),
        (233.15601, 1.1, (1.91082, 35.25)),
        (29.95262, 8.187, (1.68893, 31.07)),
        (-235.86335, 2.0, None),
        (INF, 2.62, (1.5168, 64.2)),  # 50
        (INF, 41.027, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11988821B2/example-4")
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

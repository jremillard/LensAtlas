"""US11740443B2/example-2: zoom lens, 33 elements, 8.273 to 997.667 mm, f/1.76 to 5.18. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, d12, d23, d28, d35
    1: (8.273, 1.76, 3.009, 300.438, 12.454, 2.247),
    2: (231.631, 1.8, 172.366, 69.456, 15.582, 60.744),
    3: (997.667, 5.18, 186.41, 2.844, 2.987, 125.906),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    13: (0.0, 6.3438393e-07, 7.6791228e-08, -7.7309931e-09, -3.1643996e-10, 1.5912916e-10, -1.7172261e-11, 7.0064058e-13, 1.8606267e-14, -2.8394809e-15, 6.5234868e-17, 2.5807864e-18, -1.4672685e-19, 1.9648262e-21),
    25: (0.0, 2.0128702e-07, -9.8169288e-09, 1.5316378e-09, -1.7021879e-10, 8.4370119e-12, -9.8454833e-14, -4.3453113e-15, 5.5846966e-17, 3.5313772e-19, 2.7502736e-19, -1.4230041e-20, 2.592764e-22, -1.6718312e-24),
    31: (0.0, -2.9550844e-07, 1.3826476e-08, -1.6688302e-09, 1.3398339e-11, 5.7440881e-12, -2.5059424e-13, -9.5003421e-16, 2.3332275e-16, -1.0776179e-18, -1.8494947e-19, 4.5998255e-21, -3.8123231e-23, 6.8746386e-26),
}  # fmt: skip


def rows(d12, d23, d28, d35):
    """Surfaces 1 to 64: radius, thickness, (index, Abbe number)."""
    return [
        (-19979.28502, 4.4, (1.834, 37.18)),  # 1
        (376.22459, 2.0, None),
        (375.57742, 19.637, (1.43387, 95.18)),
        (-1160.1907, 0.12, None),
        (879.73786, 9.026, (1.43875, 94.94)),  # 5
        (-2434.0696, 27.405, None),
        (387.35889, 16.262, (1.43387, 95.18)),
        (-2461.01247, 0.12, None),
        (272.85762, 16.896, (1.43875, 94.94)),
        (1978.11923, 1.818, None),  # 10
        (180.85657, 15.189, (1.43875, 94.94)),
        (409.89905, d12, None),
        (-639.7637, 2.5, (1.90619, 35.82)),
        (45.26125, 6.183, None),
        (-142.20901, 1.5, (1.9062, 37.36)),  # 15
        (76.84764, 4.882, None),
        (-82.50966, 1.5, (1.80816, 40.43)),
        (103.8806, 4.664, (1.80809, 22.76)),
        (-138.87892, 0.12, None),
        (116.72867, 10.77, (1.82942, 21.81)),  # 20
        (-34.42516, 1.5, (1.95, 33.09)),
        (205.16333, 4.02, (1.5941, 60.47)),
        (-310.87009, d23, None),
        (242.7379, 10.808, (1.437, 95.1)),
        (-124.85625, 0.12, None),  # 25
        (577.42024, 5.2, (1.437, 95.1)),
        (-349.07637, 2.02, (1.5927, 35.31)),
        (4300.17985, d28, None),
        (100.65446, 12.865, (1.437, 95.1)),
        (-597.77109, 0.128, None),  # 30
        (369.66649, 4.891, (1.437, 95.1)),
        (-549.97043, 0.12, None),
        (246.23624, 2.0, (1.87448, 33.15)),
        (90.41705, 14.4, (1.437, 95.1)),
        (-164.836, d35, None),  # 35
        (INF, 5.456, None),  # 36: stop
        (-123.75668, 2.161, (1.74287, 53.71)),
        (105.16403, 0.12, None),
        (42.81302, 6.066, (1.83102, 23.45)),
        (79.05565, 4.825, None),  # 40
        (-2672.64903, 2.5, (1.72047, 55.48)),
        (81.92592, 11.384, None),
        (-445.30361, 1.5, (1.85118, 34.46)),
        (28.49834, 7.274, (1.72396, 31.95)),
        (-133.13767, 2.162, None),  # 45
        (-59.55084, 1.5, (1.82765, 46.46)),
        (45.4726, 7.368, (1.56016, 51.59)),
        (-60.98734, 0.12, None),
        (118.4933, 8.036, (1.88994, 20.5)),
        (3965.21386, 11.953, None),  # 50
        (251.77149, 6.665, (1.64146, 59.43)),
        (-52.65705, 0.12, None),
        (-1081.71282, 3.902, (1.93599, 34.4)),
        (39.52121, 0.12, None),
        (38.73223, 12.587, (1.45836, 84.89)),  # 55
        (-112.80653, 0.12, None),
        (67.42095, 5.51, (1.7439, 30.16)),
        (-63.26034, 1.8, (1.97261, 16.53)),
        (-257.08876, 0.25, None),
        (INF, 1.0, (1.51633, 64.14)),  # 60
        (INF, 11.815, None),
        (INF, 33.0, (1.60863, 46.6)),
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.511, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11740443B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 59, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[58:-1])
    )
print(json.dumps(out))

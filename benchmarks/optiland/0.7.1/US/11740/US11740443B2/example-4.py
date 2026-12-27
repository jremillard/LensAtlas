"""US11740443B2/example-4: zoom lens, 33 elements, 8.105 to 1014.614 mm, f/1.76 to 5.24. Optiland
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

POSITIONS = {  # focal length, F-number, d12, d19, d23, d28, d35
    1: (8.105, 1.76, 2.463, 1.682, 299.727, 13.13, 2.06),
    2: (226.929, 1.8, 169.812, 1.882, 70.296, 16.258, 60.814),
    3: (1014.614, 5.24, 183.787, 1.683, 2.748, 2.635, 128.209),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    13: (0.0, 6.3438393e-07, 7.6791228e-08, -7.7309931e-09, -3.1643996e-10, 1.5912916e-10, -1.7172261e-11, 7.0064058e-13, 1.8606267e-14, -2.8394809e-15, 6.5234868e-17, 2.5807864e-18, -1.4672685e-19, 1.9648262e-21),
    25: (0.0, 2.0128702e-07, -9.8169288e-09, 1.5316378e-09, -1.7021879e-10, 8.4370119e-12, -9.8454833e-14, -4.3453113e-15, 5.5846966e-17, 3.5313772e-19, 2.7502736e-19, -1.4230041e-20, 2.592764e-22, -1.6718312e-24),
    31: (0.0, -2.9550844e-07, 1.3826476e-08, -1.6688302e-09, 1.3398339e-11, 5.7440881e-12, -2.5059424e-13, -9.5003421e-16, 2.3332275e-16, -1.0776179e-18, -1.8494947e-19, 4.5998255e-21, -3.8123231e-23, 6.8746386e-26),
}  # fmt: skip


def rows(d12, d19, d23, d28, d35):
    """Surfaces 1 to 64: radius, thickness, (index, Abbe number)."""
    return [
        (-36008.04337, 4.4, (1.834, 37.18)),  # 1
        (378.8657, 2.0, None),
        (376.42706, 18.131, (1.43387, 95.18)),
        (-1223.16988, 0.12, None),
        (818.14991, 8.613, (1.43875, 94.94)),  # 5
        (-2301.80775, 27.161, None),
        (388.21899, 15.567, (1.43387, 95.18)),
        (-2513.81139, 0.12, None),
        (276.19329, 15.665, (1.43875, 94.94)),
        (1912.08396, 1.47, None),  # 10
        (174.56396, 15.189, (1.43875, 94.94)),
        (393.61945, d12, None),
        (-689.22713, 2.5, (1.9062, 36.05)),
        (44.65746, 6.183, None),
        (-140.72112, 1.5, (1.90619, 37.8)),  # 15
        (76.48503, 4.4, None),
        (-81.78691, 1.5, (1.81247, 40.07)),
        (126.90606, 4.663, (1.8069, 22.81)),
        (-142.56847, d19, None),
        (118.59802, 10.893, (1.82922, 21.82)),  # 20
        (-34.74526, 1.5, (1.95, 33.07)),
        (200.60599, 4.02, (1.5941, 60.47)),
        (-334.12641, d23, None),
        (244.29768, 10.779, (1.437, 95.1)),
        (-123.81759, 0.12, None),  # 25
        (599.47022, 5.2, (1.4139, 100.82)),
        (-350.29665, 2.02, (1.6922, 29.64)),
        (-2944.90692, d28, None),
        (100.62182, 12.961, (1.437, 95.1)),
        (-583.48762, 0.227, None),  # 30
        (362.03413, 4.791, (1.437, 95.1)),
        (-557.09258, 0.12, None),
        (251.93172, 2.0, (1.87633, 36.03)),
        (89.93057, 14.32, (1.437, 95.1)),
        (-164.45465, d35, None),  # 35
        (INF, 5.488, None),  # 36: stop
        (-124.74549, 2.193, (1.73778, 54.22)),
        (106.94709, 0.12, None),
        (43.02425, 6.079, (1.83076, 23.46)),
        (79.9848, 4.835, None),  # 40
        (-3145.16912, 2.446, (1.71863, 47.72)),
        (81.36354, 11.327, None),
        (-453.06834, 1.537, (1.85046, 34.24)),
        (28.61001, 7.456, (1.72463, 31.52)),
        (-132.63507, 2.116, None),  # 45
        (-59.64035, 1.522, (1.82708, 46.44)),
        (45.48292, 7.364, (1.56064, 48.24)),
        (-60.92361, 0.12, None),
        (118.65254, 8.276, (1.89115, 21.12)),
        (3852.05531, 12.097, None),  # 50
        (253.74777, 6.697, (1.64109, 59.45)),
        (-52.71089, 0.12, None),
        (-1064.61974, 3.818, (1.93617, 34.38)),
        (39.44576, 0.12, None),
        (38.80144, 12.439, (1.45734, 86.56)),  # 55
        (-112.87571, 0.12, None),
        (67.68486, 5.51, (1.74321, 30.58)),
        (-63.22808, 1.8, (1.97233, 16.64)),
        (-258.70498, 0.25, None),
        (INF, 1.0, (1.51633, 64.14)),  # 60
        (INF, 11.744, None),
        (INF, 33.0, (1.60863, 46.6)),
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.509, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11740443B2/example-4")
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

"""US11740443B2/example-3: zoom lens, 33 elements, 8.12 to 1016.564 mm, f/1.76 to 5.29. Optiland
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
    1: (8.12, 1.76, 2.341, 0.961, 301.106, 12.765, 2.051),
    2: (227.365, 1.77, 172.008, 1.161, 69.423, 15.893, 60.739),
    3: (1016.564, 5.29, 186.29, 0.962, 1.323, 2.27, 128.378),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    13: (0.0, 6.3438393e-07, 7.6791228e-08, -7.7309931e-09, -3.1643996e-10, 1.5912916e-10, -1.7172261e-11, 7.0064058e-13, 1.8606267e-14, -2.8394809e-15, 6.5234868e-17, 2.5807864e-18, -1.4672685e-19, 1.9648262e-21),
    25: (0.0, 2.0128702e-07, -9.8169288e-09, 1.5316378e-09, -1.7021879e-10, 8.4370119e-12, -9.8454833e-14, -4.3453113e-15, 5.5846966e-17, 3.5313772e-19, 2.7502736e-19, -1.4230041e-20, 2.592764e-22, -1.6718312e-24),
    31: (0.0, -2.9550844e-07, 1.3826476e-08, -1.6688302e-09, 1.3398339e-11, 5.7440881e-12, -2.5059424e-13, -9.5003421e-16, 2.3332275e-16, -1.0776179e-18, -1.8494947e-19, 4.5998255e-21, -3.8123231e-23, 6.8746386e-26),
}  # fmt: skip


def rows(d12, d19, d23, d28, d35):
    """Surfaces 1 to 64: radius, thickness, (index, Abbe number)."""
    return [
        (-20835.65169, 4.4, (1.834, 37.18)),  # 1
        (376.28625, 2.0, None),
        (375.62687, 18.807, (1.43387, 95.18)),
        (-1156.15289, 0.12, None),
        (877.21908, 8.612, (1.43875, 94.94)),  # 5
        (-2415.89549, 27.219, None),
        (386.96457, 15.914, (1.43387, 95.18)),
        (-2465.67317, 0.12, None),
        (272.46329, 15.981, (1.43875, 94.94)),
        (1977.04637, 1.501, None),  # 10
        (180.39654, 15.189, (1.43875, 94.94)),
        (409.84553, d12, None),
        (-638.19838, 2.5, (1.90619, 35.98)),
        (45.23044, 6.183, None),
        (-141.97026, 1.5, (1.9062, 37.74)),  # 15
        (76.7988, 4.438, None),
        (-82.42478, 1.5, (1.80868, 40.43)),
        (111.64068, 4.663, (1.80756, 22.78)),
        (-139.1653, d19, None),
        (116.84688, 10.77, (1.82934, 21.81)),  # 20
        (-34.50935, 1.5, (1.95, 33.09)),
        (204.52983, 4.02, (1.5941, 60.47)),
        (-312.66, d23, None),
        (243.04852, 10.244, (1.437, 95.1)),
        (-124.8915, 0.12, None),  # 25
        (580.96783, 5.2, (1.437, 95.1)),
        (-345.07965, 2.02, (1.5927, 35.31)),
        (4155.82719, d28, None),
        (100.64936, 12.979, (1.437, 95.1)),
        (-598.44413, 0.201, None),  # 30
        (368.80746, 4.859, (1.437, 95.1)),
        (-554.61142, 0.12, None),
        (246.78912, 2.0, (1.87573, 33.07)),
        (90.30287, 14.369, (1.437, 95.1)),
        (-165.06917, d35, None),  # 35
        (INF, 5.443, None),  # 36: stop
        (-123.66864, 2.152, (1.74013, 53.99)),
        (106.23972, 0.12, None),
        (43.07978, 6.038, (1.82873, 23.56)),
        (79.4106, 4.793, None),  # 40
        (-2045.29618, 2.417, (1.71427, 55.75)),
        (81.84372, 11.272, None),
        (-450.84998, 1.5, (1.85111, 33.9)),
        (28.54578, 7.398, (1.72407, 31.81)),
        (-132.79641, 2.089, None),  # 45
        (-59.56628, 1.522, (1.82755, 46.41)),
        (45.48327, 7.378, (1.56028, 51.74)),
        (-60.94569, 0.12, None),
        (118.37886, 8.225, (1.89083, 20.46)),
        (4081.97394, 12.053, None),  # 50
        (251.30507, 6.682, (1.64159, 59.42)),
        (-52.64719, 0.12, None),
        (-1086.7432, 3.764, (1.9358, 34.41)),
        (39.52357, 0.12, None),
        (38.73128, 12.447, (1.4585, 86.38)),  # 55
        (-112.66691, 0.12, None),
        (67.33817, 5.51, (1.74408, 29.7)),
        (-63.27986, 1.811, (1.97235, 16.86)),
        (-256.78118, 0.25, None),
        (INF, 1.0, (1.51633, 64.14)),  # 60
        (INF, 11.915, None),
        (INF, 33.0, (1.60863, 46.6)),
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.509, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11740443B2/example-3")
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

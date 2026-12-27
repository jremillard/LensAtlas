"""US12809140B2/example-15: zoom lens, 17 elements, 18.46 to 289.77 mm, f/3.5 to 6.3. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d13, d21, d23, d32
    1: (18.46, 3.5, 0.6895, 30.0359, 1.1823, 8.8238, 12.7373),
    2: (62.76, 4.89, 28.0318, 17.0755, 2.6543, 3.4636, 29.5859),
    3: (289.77, 6.3, 49.4338, 0.683, 1.3873, 1.1826, 49.5265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (3.6043272, -1.6180909e-05, 2.1663289e-08, 2.2424617e-09, -2.0682976e-13, -8.5538991e-14),
    23: (-4.0089243, -1.8852692e-05, 8.1305761e-08, 1.0142225e-09, 8.1731054e-12, -9.9352443e-14),
    24: (-2.0305795, -1.2249763e-05, 1.1869804e-07, -1.3342843e-09, 5.8513895e-12, 9.789535e-15),
    25: (0.1384073, 2.3133367e-05, 5.6615407e-08, -9.2810737e-10, 3.5611823e-12, 1.6500812e-14),
    26: (1.9733181, 1.1980307e-05, -1.5181017e-07, 7.8052055e-10, -9.9932832e-12, 4.5841395e-14),
    27: (-1.26883395, 3.6898096e-05, -1.5377426e-07, 1.8178131e-09, -3.2199642e-11, 1.4976108e-13),
}  # fmt: skip


def rows(d5, d13, d21, d23, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (157.4611, 1.6865, (2, 25.83)),  # 1
        (63.8132, 10.2409, (1.50938, 79.72)),
        (-258.9094, 0.0998, None),
        (63.5555, 6.9534, (1.84045, 44.92)),
        (504.1819, d5, None),  # 5
        (929.0602, 0.6997, (1.9743, 31.23)),
        (25.5651, 3.385, None),
        (-62.4969, 0.6656, (1.90547, 38.27)),
        (26.7993, 0.1387, None),
        (26.7801, 3.5351, (2.00001, 15)),  # 10
        (-221.134, 1.1856, None),
        (-38.3116, 0.6438, (1.91917, 36.87)),
        (-303.3334, d13, None),
        (34.8775, 3.0582, (1.74188, 27.91)),
        (-89.1638, 1.5, None),  # 15
        (INF, 5.9022, None),  # 16: stop
        (28.3202, 4.8548, (1.436, 67)),
        (-21.1007, 0.6288, (2, 23.43)),
        (68.8059, 0.1001, None),
        (25.8884, 3.9769, (1.43599, 90.9)),  # 20
        (-65.1843, d21, None),
        (-185.4158, 0.6539, (1.58011, 68.95)),
        (52.1725, d23, None),
        (23.2819, 6.0124, (1.73003, 56.22)),
        (-29.5932, 1.1859, None),  # 25
        (61.6022, 0.6538, (1.79821, 49.24)),
        (17.9068, 11.1029, None),
        (31.5345, 6.8066, (1.82125, 23.94)),
        (-18.6551, 0.6704, (1.92565, 36.2)),
        (52.7475, 1.6164, None),  # 30
        (-99.9242, 0.6577, (1.93842, 34.9)),
        (78.9199, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-15")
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

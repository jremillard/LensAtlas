"""US12809140B2/example-11: zoom lens, 17 elements, 17.55 to 275.58 mm, f/3.51 to 6.3. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d13, d21, d23, d25, d32
    1: (17.55, 3.51, 0.6973, 35.4244, 1.201, 9.0199, 2.3939, 12.017),
    2: (59.68, 4.89, 33.2488, 14.0508, 2.2658, 3.5302, 2.7264, 35.6973),
    3: (275.58, 6.3, 79.4333, 0.7007, 3.02, 1.1948, 2.394, 57.0325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (-3.0439918, 1.7480109e-07, -4.2159867e-08, 1.9987386e-09, -5.3323539e-12, -2.8682006e-14),
    23: (-4.6825168, -4.6099737e-07, 4.1635099e-08, 3.0057263e-10, 7.6694721e-12, -5.5540072e-14),
    24: (-2.293016, -9.4104338e-06, 1.3328807e-07, -1.6564981e-09, 6.0744842e-12, 2.1698634e-14),
    25: (0.2307377, 2.5524314e-05, 6.7592446e-08, -1.2365936e-09, 4.4830362e-12, 2.0213174e-14),
    26: (-5.9999978, 1.6128962e-05, -9.4724957e-08, 1.7355568e-10, -3.7818597e-12, -1.2477297e-14),
    27: (-1.3296136, 3.4097087e-05, -1.3466461e-07, 2.4090531e-09, -4.5320862e-11, 1.9115894e-13),
}  # fmt: skip


def rows(d5, d13, d21, d23, d25, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (158.1289, 1.5778, (1.96687, 31.99)),  # 1
        (86.8636, 6.7578, (1.50204, 80.84)),
        (-382.1573, 0.0998, None),
        (84.5257, 4.936, (1.54601, 74.14)),
        (806.2757, d5, None),  # 5
        (-695.0153, 0.9102, (1.76763, 52.37)),
        (22.9882, 5.1063, None),
        (-114.8877, 0.7434, (1.71747, 56.85)),
        (23.1796, 0.0999, None),
        (23.5954, 4.0857, (1.99707, 23.29)),  # 10
        (126.7586, 2.125, None),
        (-47.4841, 0.7059, (1.81872, 47.14)),
        (-186.7701, d13, None),
        (31.7917, 3.4415, (1.675, 31.79)),
        (-105.8188, 5.3672, None),  # 15
        (INF, 2.8339, None),  # 16: stop
        (26.417, 4.834, (1.43599, 90.9)),
        (-23.054, 0.6414, (2.00001, 24.69)),
        (77.593, 0.1, None),
        (24.8294, 3.6008, (1.49647, 81.69)),  # 20
        (-77.1805, d21, None),
        (-68.2576, 0.6416, (1.55699, 72.47)),
        (37.0777, d23, None),
        (21.2101, 4.7248, (1.74152, 55.04)),
        (-30.5017, d25, None),  # 25
        (238.9625, 0.6417, (1.7694, 52.19)),
        (17.9749, 8.8373, None),
        (59.8409, 6.3839, (1.82444, 23.78)),
        (-15.0655, 0.6669, (1.9234, 36.43)),
        (-142.834, 0.7323, None),  # 30
        (-50.8797, 0.6736, (2, 28.6)),
        (2984.9416, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-11")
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

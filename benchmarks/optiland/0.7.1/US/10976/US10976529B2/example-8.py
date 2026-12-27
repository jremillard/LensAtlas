"""US10976529B2/example-8: zoom lens, 30 elements, 9.294 to 715.634 mm, f/1.76 to 3.64. Optiland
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

POSITIONS = {  # focal length, F-number, d10, d20, d22, d30
    1: (9.294, 1.76, 3.558, 295.79, 1.234, 2.228),
    2: (148.703, 1.76, 169.729, 79.078, 8.881, 45.122),
    3: (715.634, 3.64, 194.394, 3.806, 1.835, 102.774),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    11: (0.0, -1.8505954e-21, 4.0660287e-07, -6.479624e-09, 8.4021729e-10, -4.5016908e-11, 4.3463314e-13, 3.5919548e-14, -8.9257498e-16),
    22: (0.0, -7.1721817e-22, 1.6421968e-07, -5.6511999e-09, 1.7414539e-10, 7.4176985e-13, -9.7299399e-14, 1.1281878e-15, -4.4848875e-19),
    26: (0.0, 6.6507804e-22, -2.8081272e-07, -8.0962001e-09, 2.8172499e-10, -1.6052722e-12, -1.0541094e-13, 2.1399424e-15, -1.0917621e-17),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 58: radius, thickness, (index, Abbe number)."""
    return [
        (2341.52765, 4.4, (1.834, 37.16)),  # 1
        (370.74511, 1.81, None),
        (361.75048, 24.411, (1.43387, 95.18)),
        (-613.06146, 32.681, None),
        (384.06909, 14.731, (1.43387, 95.18)),  # 5
        (INF, 0.12, None),
        (299.4411, 18.371, (1.43387, 95.18)),
        (INF, 3.195, None),
        (173.87588, 13.692, (1.43875, 94.94)),
        (303.78007, d10, None),  # 10
        (-2777777.77778, 2.8, (1.90366, 31.31)),
        (58.15885, 7.102, None),
        (-88.2641, 1.6, (2.0033, 28.27)),
        (192.25428, 5.088, None),
        (-62.04194, 1.6, (1.9165, 31.6)),  # 15
        (94.22893, 7.203, (1.89286, 20.36)),
        (-75.05917, 0.12, None),
        (673.91956, 7.541, (1.80518, 25.43)),
        (-52.33776, 1.62, (1.804, 46.58)),
        (5059.58566, d20, None),  # 20
        (179.69971, 9.722, (1.497, 81.54)),
        (-188.03022, d22, None),
        (123.45809, 13.054, (1.437, 95.1)),
        (-153.95948, 2.0, (1.5927, 35.31)),
        (-737.02839, 0.25, None),  # 25
        (175.64853, 9.306, (1.437, 95.1)),
        (-201.64141, 0.12, None),
        (251.36711, 2.0, (2.0509, 26.94)),
        (97.5978, 11.267, (1.53172, 48.84)),
        (-238.90648, d30, None),  # 30
        (INF, 4.705, None),  # 31: stop
        (-193.06031, 1.4, (1.7725, 49.6)),
        (64.73569, 0.12, None),
        (45.25973, 4.213, (1.80518, 25.42)),
        (133.62499, 2.287, None),  # 35
        (-174.01273, 1.4, (1.48749, 70.24)),
        (88.24694, 8.91, None),
        (-60.44404, 2.082, (1.8044, 39.59)),
        (55.95349, 7.891, (1.80518, 25.43)),
        (-40.80462, 0.534, None),  # 40
        (-40.09223, 2.146, (1.90366, 31.31)),
        (62.69037, 6.807, (1.65844, 50.88)),
        (-79.09855, 0.12, None),
        (195.79835, 13.996, (1.673, 38.26)),
        (-195.79835, 7.925, None),  # 45
        (201.31186, 13.282, (1.63854, 55.38)),
        (-93.62073, 0.12, None),
        (139.12712, 9.328, (1.90366, 31.31)),
        (40.70591, 1.803, None),
        (42.05995, 6.965, (1.51633, 64.14)),  # 50
        (-66.27325, 0.12, None),
        (66.17707, 5.095, (1.48749, 70.24)),
        (-66.17707, 1.4, (1.91082, 35.25)),
        (INF, 0.25, None),
        (INF, 1.0, (1.51633, 64.14)),  # 55
        (INF, 33.0, (1.60863, 46.6)),
        (INF, 13.2, (1.51633, 64.14)),
        (INF, 17.25, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10976529B2/example-8")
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
    # From surface 53, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[52:-1])
    )
print(json.dumps(out))

"""US10976529B2/example-7: zoom lens, 30 elements, 9.296 to 715.803 mm, f/1.76 to 3.64. Optiland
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
    1: (9.296, 1.76, 2.869, 290.726, 1.565, 3.034),
    2: (148.738, 1.76, 165.532, 75.328, 8.918, 48.415),
    3: (715.803, 3.64, 191.527, 3.98, 1.922, 100.765),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    11: (0.0, -1.8505954e-21, 4.0660287e-07, -6.479624e-09, 8.4021729e-10, -4.5016908e-11, 4.3463314e-13, 3.5919548e-14, -8.9257498e-16),
    22: (0.0, -7.1721817e-22, 1.6421968e-07, -5.6511999e-09, 1.7414539e-10, 7.4176985e-13, -9.7299399e-14, 1.1281878e-15, -4.4848875e-19),
    26: (0.0, 6.6507804e-22, -2.8081272e-07, -8.0962001e-09, 2.8172499e-10, -1.6052722e-12, -1.0541094e-13, 2.1399424e-15, -1.0917621e-17),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 58: radius, thickness, (index, Abbe number)."""
    return [
        (2228.04113, 4.4, (1.834, 37.16)),  # 1
        (367.06923, 1.81, None),
        (359.4053, 24.531, (1.43387, 95.18)),
        (-624.51654, 32.826, None),
        (369.5155, 15.356, (1.43387, 95.18)),  # 5
        (INF, 0.12, None),
        (307.14033, 17.993, (1.43387, 95.18)),
        (INF, 2.968, None),
        (172.83233, 14.896, (1.43875, 94.94)),
        (308.57966, d10, None),  # 10
        (26055.53774, 2.8, (1.90366, 31.31)),
        (57.34109, 8.518, None),
        (-83.37319, 1.6, (2.0033, 28.27)),
        (221.65394, 6.135, None),
        (-64.16739, 1.6, (1.9165, 31.6)),  # 15
        (114.88027, 6.792, (1.89286, 20.36)),
        (-76.57136, 0.12, None),
        (798.34352, 8.549, (1.80518, 25.43)),
        (-46.55249, 1.62, (1.804, 46.58)),
        (2609.74112, d20, None),  # 20
        (174.2772, 9.71, (1.497, 81.54)),
        (-210.8588, d22, None),
        (135.6476, 12.185, (1.437, 95.1)),
        (-169.54876, 2.0, (1.5927, 35.31)),
        (-546.16756, 0.25, None),  # 25
        (192.5944, 9.318, (1.437, 95.1)),
        (-190.90607, 0.12, None),
        (248.17893, 2.0, (1.8, 29.84)),
        (94.58806, 12.062, (1.437, 95.1)),
        (-220.54891, d30, None),  # 30
        (INF, 4.983, None),  # 31: stop
        (-154.51304, 1.4, (1.7725, 49.6)),
        (51.80272, 0.12, None),
        (44.85375, 3.969, (2.0509, 26.94)),
        (115.69028, 2.181, None),  # 35
        (-255.89247, 1.4, (1.48749, 70.24)),
        (97.05197, 8.874, None),
        (-66.05306, 4.986, (1.8044, 39.59)),
        (56.3401, 9.745, (1.80518, 25.43)),
        (-40.96802, 0.473, None),  # 40
        (-40.12265, 1.4, (1.90366, 31.31)),
        (60.99177, 7.416, (1.65844, 50.88)),
        (-81.02404, 0.12, None),
        (212.34105, 5.98, (1.673, 38.26)),
        (-212.34105, 11.446, None),  # 45
        (200.81869, 17.154, (1.63854, 55.38)),
        (-94.23167, 0.12, None),
        (138.79283, 6.473, (1.90366, 31.31)),
        (41.16808, 0.951, None),
        (41.35994, 7.024, (1.51633, 64.14)),  # 50
        (-68.27531, 0.12, None),
        (68.77618, 4.978, (1.48749, 70.24)),
        (-68.77618, 1.4, (1.91082, 35.25)),
        (INF, 0.25, None),
        (INF, 1.0, (1.51633, 64.14)),  # 55
        (INF, 33.0, (1.60863, 46.6)),
        (INF, 13.2, (1.51633, 64.14)),
        (INF, 17.322, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10976529B2/example-7")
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

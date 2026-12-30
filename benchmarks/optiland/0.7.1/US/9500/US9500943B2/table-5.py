"""Immersion lithography system with 4 mirrors, 5:1, NA 1.2, fourth example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193306  # um
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 74.5841  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 2.22245e-08, 1.47956e-13, -1.47977e-17, 1.83827e-21, -3.79672e-26, 6.22409e-31),
    9: (0.0, -1.37639e-09, -9.27463e-14, -2.38568e-18, -4.7873e-22, 4.14849e-26, -2.22906e-30),
    12: (0.0, -4.17158e-09, 1.5309e-13, -4.47592e-18, 4.68099e-22, -2.64998e-26, 6.1222e-31),
    14: (0.0, 1.56073e-09, 1.95837e-14, 1.84638e-18, -8.80727e-23, 1.81493e-27, -1.48191e-32),
    15: (0.0, -3.82817e-11, 1.56504e-13, -2.89929e-16, 1.684e-20, -5.96465e-25, 1.20191e-29),
    18: (0.0, 3.81649e-08, -1.10034e-12, -3.6909e-16, 1.33858e-20, 6.34523e-25, -3.45549e-29),
    19: (0.0, -3.14004e-08, 2.87908e-13, -1.32597e-17, 2.02315e-22, -5.49818e-27, -4.9709e-32),
    26: (0.0, -5.2126e-09, -2.97679e-14, -4.97667e-19, 1.15081e-23, -9.40202e-29, 5.04787e-34),
    35: (0.0, 4.99776e-08, -8.99272e-13, 6.60787e-17, 4.38434e-22, -4.24581e-26, 4.81058e-30),
    37: (0.0, 2.60785e-07, 4.7805e-11, 5.21548e-15, 1.26891e-18, 1.53552e-22, 4.32477e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 8.0, 1.5603261),  # 1
    (INF, 33.0, None),
    (-257.430738, 22.9375, 1.5603261),
    (-238.83712, 1.0, None),
    (226.6845, 59.5357, 1.5603261),  # 5
    (-908.69406, 202.748, None),
    (-165.20501, 20.0, 1.5603261),
    (-669.93146, 45.4417, None),
    (-268.55154, -45.4417, "mirror"),
    (-669.93146, -20.0, 1.5603261),  # 10
    (-165.20501, -182.748, None),
    (-1101.443, 476.5531, "mirror"),
    (-410.99944, -182.7518, "mirror"),
    (-392.236848, 164.9642, "mirror"),
    (-971.543491, 28.4827, 1.5603261),  # 15
    (239.45495, 38.2383, None),
    (-497.63245, 20.0, 1.5603261),
    (184.790282, 89.6638, None),
    (971.788966, 48.7904, 1.5603261),
    (-290.43245, 1.0, None),  # 20
    (1036.93127, 60.0, 1.5603261),
    (1015.63994, 19.7285, None),
    (-2533.07822, 63.4343, 1.5603261),
    (-278.02969, 31.4485, None),
    (-1388.36824, 40.8485, 1.5603261),  # 25
    (-7949.758, 1.0, None),
    (INF, 1.0, None),
    (479.05778, 35.6437, 1.5603261),
    (1637.29836, 1.0, None),
    (329.32813, 44.1312, 1.5603261),  # 30
    (1053.3753, 1.0, None),
    (200.35146, 57.3982, 1.5603261),
    (515.50441, 1.0, None),
    (118.38756, 60.5521, 1.5603261),
    (247.968518, 1.0, None),  # 35
    (81.03425, 37.8815, 1.5014548),
    (94.258347, 1.0, None),
    (81.71932, 35.7388, 1.5014548),
    (INF, 1.0, 1.43664),  # 39
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9500943B2/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))

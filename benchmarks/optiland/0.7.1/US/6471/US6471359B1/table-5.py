"""Wide projection lens for a flat television, 11.195 mm, field 80.8 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.56  # no value depends on it
DISTANCE = 532.006748  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (2.906907, 1.86893e-06, -4.35502e-10),
    2: (-2.302706, 7.35731e-06, -7.23276e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (75.06456, 3.8, 1.492),  # 1
    (30.58247, 11.144823, None),
    (96.60368, 12.0, 1.566707),
    (-75.09012, 2.0, 1.755198),
    (-450.64453, 1.266914, None),  # 5
    (94.89034, 2.6, 1.744),
    (17.75563, 9.911742, None),
    (-38.83772, 8.8, 1.567334),
    (-16.12728, 2.6, 1.744),
    (-163.58055, 1.547785, None),  # 10
    (160.09996, 8.2, 1.623261),
    (-40.58371, 58.504455, None),
    (INF, 9.857715, None),
    (1629.64737, 2.8, 1.716998),
    (17.76734, 8.655699, 1.755199),  # 15
    (-100.02345, 10.993888, None),
    (268.90957, 7.47383, 1.487489),
    (-20.40146, 2.2, 1.755198),
    (37.06064, 9.103066, 1.487489),
    (-46.75565, 0.1, None),  # 20
    (59.53424, 8.740083, 1.60311),
    (-49.647, 14.0, None),
    (INF, 1.0, 1.516798),
    (INF, 1.5, None),
    (INF, 27.0, 1.647689),  # 25
    (INF, 27.0, 1.846662),
    (INF, 0.7, 1.516798),
    (INF, 2.5, None),
    (INF, 1.1, 1.516798),
    (INF, 0.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6471359B1/table-5")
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))

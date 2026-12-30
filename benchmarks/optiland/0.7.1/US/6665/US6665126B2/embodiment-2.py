"""Lithography lens with mirrors, 193 nm, NA 0.7, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 57
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    59: (0.0, 2.84543e-10, -1.21419e-13, -2.94548e-18, -1.12803e-22, 1.07208e-27, 6.06134e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (443.12451, 16.0, 1.560289),  # 1
    (-18962.23411, 82.0, None),
    (INF, 408.713716, None),
    (INF, 0.0, None),
    (513.10831, 35.0, 1.560289),  # 5
    (-789.1984, 7.958704, None),
    (-431.08447, 15.0, 1.560289),
    (2470.39244, 39.539157, None),
    (-305.22015, 15.0, 1.560289),
    (-2422.57208, 38.046226, None),  # 10
    (-202.24219, 15.0, 1.560289),
    (-372.89974, 12.390873, None),
    (INF, 1e-05, "mirror"),
    (277.5861, 12.390873, "mirror"),
    (372.89974, 15.0, 1.560289),  # 15
    (202.24219, 38.046226, None),
    (2422.57208, 15.0, 1.560289),
    (305.22015, 39.539157, None),
    (-2470.39244, 15.0, 1.560289),
    (431.08447, 7.958704, None),  # 20
    (789.1984, 35.0, 1.560289),
    (-513.10831, 444.481741, None),
    (INF, 0.0, None),
    (INF, 63.77886, None),
    (390.52726, 31.324696, 1.560289),  # 25
    (-683.31437, 6.752019, None),
    (1069.12804, 24.466364, 1.560289),
    (-1717.09522, 19.648878, None),
    (-271.40065, 24.662421, 1.560289),
    (585.28487, 4.258045, None),  # 30
    (1037.54513, 47.522078, 1.560289),
    (-299.20504, 1.0, None),
    (1517.35976, 14.493847, 1.560289),
    (-1667.38733, 29.793625, None),
    (374.98529, 38.496191, 1.560289),  # 35
    (215.15028, 58.056542, None),
    (-244.39173, 20.364718, 1.560289),
    (-481.59968, 1.0, None),
    (685.96658, 50.0, 1.560289),
    (-466.91597, 124.805511, None),  # 40
    (337.88037, 26.730825, 1.560289),
    (60685.02516, 1.0, None),
    (307.00084, 25.717686, 1.560289),
    (173.62675, 54.50137, None),
    (-283.94563, 28.052025, 1.560289),  # 45
    (-1327.6013, 127.853517, None),
    (-457.68711, 32.289214, 1.560289),
    (-280.72637, 1.0, None),
    (350.95083, 33.551443, 1.560289),
    (233.87449, 11.0, None),  # 50
    (316.35603, 44.382117, 1.560289),
    (-1117.4255, 1.0, None),
    (218.72076, 22.816384, 1.560289),
    (170.60059, 13.06678, None),
    (248.49595, 27.215517, 1.560289),  # 55
    (2867.70932, -0.636677, None),
    (INF, 5.190673, None),
    (159.10817, 37.337945, 1.560289),
    (450.28461, 13.813926, None),
    (4993.99819, 56.358019, 1.560289),  # 60
    (125.35419, 8.227596, None),
    (178.76516, 35.546249, 1.560289),
    (-544.56516, 0.1, None),
    (111.13737, 65.0, 1.501436),
    (633.24492, 0.1, None),  # 65
    (218.73155, 30.206802, 1.501436),
    (-335.35055, 12.082469, None),  # 67
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665126B2/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))

"""Lithography lens with beam splitter cube and concave mirror, 157 nm, NA 0.85, table 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 43
EPD = 1.0  # no value depends on it
DISTANCE = 38.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-8.2674, 9.69547396e-09, 3.85084728e-13, 9.5528551e-18, -6.58796063e-23, 2.79275677e-26),
    11: (-0.3754, 8.42845132e-09, -7.5051569e-14, 2.22413384e-18, -3.53515885e-23, 7.39923488e-28),
    13: (-0.3754, 8.42845132e-09, -7.5051569e-14, 2.22413384e-18, -3.53515885e-23, 7.39923488e-28),
    30: (0.5601, -1.14959532e-08, 3.08629311e-13, 2.07236702e-17, 5.8665066e-22, 6.1360708e-26),
    33: (0.2868, 6.67207953e-11, -4.9780375e-13, 4.80489318e-19, -1.38204305e-22, 1.94531348e-26),
    44: (2091.5439, 3.13012283e-08, -5.72008907e-13, -1.3110828e-17, -8.09547547e-22, 8.5232343e-26),
    49: (-5.8397, 1.10477666e-08, 2.52775507e-13, -1.68731533e-16, -1.19380083e-21, 3.87096991e-25),
    51: (3.4377, -2.63399373e-07, -8.30418097e-12, -4.51222485e-15, 9.13574688e-21, -1.71880756e-22),
    53: (101.721, -3.76207378e-08, -3.45079172e-11, 2.0730087e-14, -7.25288582e-18, 6.5376858e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.0, 1.5584098),  # 1
    (INF, 23.9182042, None),
    (199.53773, 14.7613559, 1.5584098),
    (443.737791, 67.0, None),
    (INF, 62.4014594, 1.5584098),  # 5
    (INF, -62.4014594, "mirror"),
    (INF, -343.592135, None),
    (316.106238, -11.2495751, 1.5584098),
    (7442.25424, -29.5389704, None),
    (263.732452, -12.4062728, 1.5584098),  # 10
    (868.481615, -29.7271563, None),
    (257.440457, 29.7271563, "mirror"),
    (868.481615, 12.4062728, 1.5584098),
    (263.732452, 29.5389704, None),
    (7442.25424, 11.2495751, 1.5584098),  # 15
    (316.106238, 343.592135, None),
    (INF, 62.4014594, 1.5584098),
    (INF, 48.3389459, 1.5584098),
    (INF, 27.8212813, None),
    (INF, -36.8195842, "mirror"),  # 20
    (2244.00361, -11.9622074, 1.5584098),
    (323.699837, -24.2334625, None),
    (INF, -15.0, None),
    (INF, -206.21224, None),
    (-1160.91962, -33.7014498, 1.5584098),  # 25
    (300.594054, -1.0, None),
    (-219.885206, -36.8104663, 1.5584098),
    (7994.35656, -56.4609011, None),
    (381.114895, -10.0, 1.5584098),
    (-333.173618, -1.0, None),  # 30
    (-178.904178, -10.0, 1.5584098),
    (-122.043438, -163.650668, None),
    (-313.643263, -10.0, 1.5584098),
    (-353.057551, -15.3454138, None),
    (-3818.53291, -27.7550033, 1.5584098),  # 35
    (294.000625, -1.0, None),
    (-195.839742, -10.0, 1.5584098),
    (-120.571402, -27.450978, None),
    (-166.243416, -25.6638894, 1.5584098),
    (-419.897331, -1.0, None),  # 40
    (-164.509546, -26.839102, 1.5584098),
    (-511.73869, -6.37790161, None),
    (INF, -6.57762033, None),
    (6713.18337, -13.2328396, 1.5584098),
    (-166.548553, -35.8956742, None),  # 45
    (-2733.51846, -23.0995075, 1.5584098),
    (292.750519, -1.0, None),
    (-122.412324, -51.6650342, 1.5584098),
    (-4516.08116, -3.05819652, None),
    (-100.913352, -47.5106798, 1.5584098),  # 50
    (-279.584872, -1.0, None),
    (-183.616913, -30.6871732, 1.5584098),
    (964.119118, -2.8410917, None),
    (INF, -10.0, 1.5584098),
    (INF, -9.76056889, None),  # 55
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136220B2/table-13")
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

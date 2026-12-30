"""Lithography lens for the mercury i line, NA 0.7, 3 aspheric surfaces. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.3655  # um
STOP = 38
EPD = 1.0  # no value depends on it
DISTANCE = 32.0  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 1.27733171e-07, -5.0043717e-12, 3.30032423e-16, 9.45747416e-21, -8.90830573e-24, 2.19646028e-27),
    6: (0.0, 1.18195961e-07, 3.80599397e-12, -2.47232851e-15, 5.6119565e-19, -8.6602859e-23, 6.89083138e-27),
    21: (0.0, 4.49761819e-08, -1.61311907e-12, 2.03519674e-16, -2.44484189e-20, 2.03153768e-24, -6.76960872e-29),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 9.331875137, 0.999982),  # 1
    (340.551527021, 39.715891248, 1.50393369),
    (-186.309929743, 0.75, 0.999982),
    (141.542483671, 33.383357176, 1.50393369),
    (-163.899893068, 2.610573086, 0.999982),  # 5
    (-123.871118429, 7.0, 1.50393369),
    (95.611801386, 22.280386062, 0.999982),
    (-250.168881171, 7.0, 1.50393369),
    (133.629519296, 24.530065417, 0.999982),
    (-128.592330546, 7.0, 1.50393369),  # 10
    (435.996432153, 13.632837749, 0.999982),
    (-327.49628989, 13.886025688, 1.50393369),
    (-155.059472033, 0.75, 0.999982),
    (-440.82652734, 15.677208019, 1.50393369),
    (-179.925282435, 0.75, 0.999982),  # 15
    (341.908495115, 33.200091325, 1.50393369),
    (-255.826237407, 0.75, 0.999982),
    (178.301539478, 33.239991729, 1.50393369),
    (-1226.293037186, 0.75, 0.999982),
    (194.943899883, 28.359618223, 1.50393369),  # 20
    (-749.005002551, 0.75, 0.999982),
    (271.050782514, 7.0, 1.50393369),
    (105.634522505, 28.202734052, 0.999982),
    (-306.029742311, 7.0, 1.50393369),
    (150.004855021, 22.462721757, 0.999982),  # 25
    (-187.32955554, 7.0, 1.50393369),
    (304.969854455, 35.116466032, 0.999982),
    (-81.033917535, 7.0, 1.50393369),
    (-2073.312944549, 6.385902439, 0.999982),
    (-442.663004679, 32.545158129, 1.50393369),  # 30
    (-134.81976761, 0.75, 0.999982),
    (-1759.111734795, 40.360645854, 1.50393369),
    (-162.361009862, 0.75, 0.999982),
    (-18055.541517736, 48.544948355, 1.50393369),
    (-158.866051572, 1.645215163, 0.999982),  # 35
    (-156.407134239, 12.0, 1.61906768),
    (-6393.529232283, 6.6, 0.999982),
    (INF, 1.0, 0.999982),
    (817.305563716, 54.187957856, 1.50393369),
    (-220.943401929, 2.092015373, 0.999982),  # 40
    (-214.391627564, 12.0, 1.61906768),
    (-436.013733754, 0.75, 0.999982),
    (481.940058078, 41.665592502, 1.50393369),
    (-670.182657522, 0.75, 0.999982),
    (409.406477442, 12.0, 1.61906768),  # 45
    (187.02483205, 1.409033148, 0.999982),
    (188.788044323, 58.072022509, 1.50393369),
    (10342.156208557, 0.75, 0.999982),
    (261.200133621, 27.412944131, 1.50393369),
    (769.684170935, 0.75, 0.999982),  # 50
    (189.162055169, 24.892089316, 1.50393369),
    (349.166399485, 0.75, 0.999982),
    (162.346317469, 54.86850882, 1.50393369),
    (914.235997056, 4.515179029, 0.999982),
    (INF, 94.622944676, 1.50393369),  # 55
    (INF, 0.8, 0.999982),
    (INF, 4.0, 1.50393369),
    (INF, 12.0, 0.999982),  # 58
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6806942B2/table-9")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))

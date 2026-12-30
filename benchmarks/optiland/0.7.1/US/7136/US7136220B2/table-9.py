"""Lithography lens with beam splitter cube and concave mirror, 157 nm, NA 0.85, table 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 36.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, 1.04640884e-08, -2.57475601e-13, 3.06797772e-18, 1.94870443e-23, -7.46385558e-27),
    15: (0.0, 1.04640884e-08, -2.57475601e-13, 3.06797772e-18, 1.94870443e-23, -7.46385558e-27),
    24: (0.0, -7.13990574e-09, -1.35264655e-14, 6.48624293e-19, -5.62509028e-23, 2.5965246e-27),
    28: (0.0, -7.95254514e-09, -7.80452867e-14, -2.43223099e-18, 4.92409344e-23, -4.19810623e-27),
    31: (0.0, 4.10975771e-09, -2.73153196e-13, 7.14198196e-18, -1.61807189e-22, 9.86703826e-27),
    35: (0.0, 7.00310825e-09, 1.20244435e-13, -3.51580138e-18, 3.42245084e-22, -3.11947273e-26),
    42: (0.0, 1.80096458e-08, -1.33625616e-12, 6.82498346e-17, -2.64540518e-21, 7.09932519e-26),
    50: (0.0, 6.42495703e-08, 5.84775613e-12, 2.04866458e-16, -3.87301369e-20, 7.97241968e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.0, 1.55840983),  # 1
    (INF, 60.0, None),
    (INF, 50.0, 1.55840983),
    (INF, -50.0, "mirror"),
    (INF, -5.0, None),  # 5
    (-332.58543, -22.3583259, 1.55840983),
    (-22454.8684, -450.835057, None),
    (286.59349, -15.0, 1.55840983),
    (1215.99013, -32.4762714, None),
    (222.86479, -15.0, 1.55840983),  # 10
    (788.820186, -32.0529617, None),
    (259.09315, 32.0529617, "mirror"),
    (788.820186, 15.0, 1.55840983),
    (222.86479, 32.4762714, None),
    (1215.99013, 15.0, 1.55840983),  # 15
    (286.59349, 450.835055, None),
    (-22454.8684, 22.3583259, 1.55840983),
    (-332.58543, 5.0, None),
    (INF, 50.0, 1.55840983),
    (INF, 50.0, 1.55840983),  # 20
    (INF, 70.0, None),
    (INF, -60.0, "mirror"),
    (-246.798658, -25.384365, 1.55840983),
    (-835.592238, -33.6631832, None),
    (440.218287, -18.008239, 1.55840983),  # 25
    (423.205967, -79.9067472, None),
    (-567.883746, -30.05, 1.55840983),
    (-321.681993, -18.1933939, None),
    (-904.592152, -23.3244222, 1.55840983),
    (763.411474, -245.513171, None),  # 30
    (-565.688258, -30.05, 1.55840983),
    (-193.227636, -12.2512368, None),
    (-241.997278, -38.6061659, 1.55840983),
    (4544.07315, -14.2984402, None),
    (-296.820934, -17.5884258, 1.55840983),  # 35
    (-175.336055, -27.2650443, None),
    (-237.489172, -38.4115826, 1.55840983),
    (49242.8835, -22.8600569, None),
    (INF, 8.96284367, None),
    (-253.223278, -57.4530826, 1.55840983),  # 40
    (314.497244, -7.27683613, None),
    (333.502401, -18.5574246, 1.55840983),
    (-167.175913, -18.1862897, None),
    (-240.395345, -51.0585724, 1.55840983),
    (324.77248, -1.3, None),  # 45
    (-144.34532, -36.8561013, 1.55840983),
    (-454.324516, -1.3, None),
    (-214.719835, -36.7468454, 1.55840983),
    (-973.887507, -1.3, None),
    (-169.387388, -48.9110178, 1.55840983),  # 50
    (1128.5309, -1.2, None),
    (INF, -10.0, 1.55840983),
    (INF, -8.0, None),  # 53
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136220B2/table-9")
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

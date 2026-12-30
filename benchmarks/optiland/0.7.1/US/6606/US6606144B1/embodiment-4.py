"""Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 61.517734  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.739e-08, -3.04719e-12, 1.03626e-16, 9.33452e-21, -2.59784e-24, 2.8186e-28),
    4: (0.0, 5.25544e-09, -4.71274e-13, 5.46888e-17, -1.77219e-21, 2.49175e-27, 4.42229e-30),
    13: (0.0, -3.78457e-09, -1.41446e-13, -2.31375e-18, -7.21926e-23, -4.0732e-28, -5.95894e-32),
    20: (0.0, 6.07276e-08, -7.00544e-12, 7.609e-17, 2.0118e-20, -1.60443e-24, 8.56074e-29),
    29: (0.0, 1.57329e-08, -1.67548e-15, -3.04998e-18, -4.99814e-24, 5.52478e-28, -6.84401e-33),
    39: (0.0, -1.83007e-08, -3.20743e-12, 4.74775e-17, -9.90352e-21, 2.69071e-24, -1.70233e-28),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (850.22148, 15.762264, 1.560326),  # 1
    (258.78675, 32.754986, None),
    (-120.04708, 29.316457, 1.560326),
    (-1436.64708, 14.15483, None),
    (-262.93413, 49.861514, 1.560326),  # 5
    (-204.39549, 1.0, None),
    (4807.74825, 47.706981, 1.560326),
    (-334.63584, 1.0, None),
    (943.0275, 38.323507, 1.560326),
    (-755.20042, 52.297712, None),  # 10
    (314.4543, 52.29537, 1.560326),
    (-1342.07699, 1.0, None),
    (220.89539, 44.997489, 1.560326),
    (1112.83084, 35.915976, None),
    (578.45483, 47.943238, 1.560326),  # 15
    (137.07988, 34.945536, None),
    (-290.2403, 22.82165, 1.560326),
    (284.15051, 19.770859, None),
    (-144.74289, 15.0, 1.560326),
    (182.1766, 18.923653, None),  # 20
    (-316.81092, 50.0, 1.560326),
    (-235.35205, 1.0, None),
    (-1288.79277, 48.502244, 1.560326),
    (-310.15694, 87.817988, None),
    (280.0, 44.217287, 1.501455),  # 25
    (-726.8142, 1.0, None),
    (INF, 34.906154, None),
    (-321.35755, 24.106015, 1.560326),
    (527.1445, 3.20893, None),
    (526.07539, 41.883852, 1.560326),  # 30
    (-420.10068, 1.0, None),
    (501.17942, 44.518152, 1.560326),
    (-518.35529, 23.847453, None),
    (187.0562, 37.766684, 1.560326),
    (401.71759, 3.209637, None),  # 35
    (150.18738, 50.0, 1.560326),
    (247.90367, 7.654279, None),
    (129.8809, 35.932549, 1.560326),
    (296.77641, 6.269996, None),
    (-55171.62371, 50.0, 1.501455),  # 40
    (8863.22783, 11.723518, None),  # 41
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606144B1/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))

"""Lithography lens for 248 nm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 92.999153  # of the object

ROWS = [  # radius, thickness, index
    (487.09105, 15.892489, 1.508379),  # 1
    (301.00614, 7.897242, None),
    (486.79059, 21.805761, 1.508379),
    (-368.41049, 1.298876, None),
    (340.1505, 21.562899, 1.508379),  # 5
    (-606.00292, 1.333304, None),
    (287.07548, 21.350347, 1.508379),
    (INF, 2.883904, None),
    (225.35169, 20.352133, 1.508379),
    (-1279.78956, 0.5, None),  # 10
    (INF, 12.5, 1.508379),
    (83.69915, 19.563556, None),
    (-581.88932, 11.0, 1.508379),
    (119.62709, 20.626759, None),
    (-138.0834, 12.5, 1.508379),  # 15
    (INF, 20.147075, None),
    (-189.97235, 12.5, 1.508379),
    (INF, 5.756002, None),
    (-448.27193, 19.796294, 1.508379),
    (-185.83886, 0.500391, None),  # 20
    (1188.90184, 27.652354, 1.508379),
    (-245.34693, 0.513616, None),
    (541.85415, 30.699496, 1.508379),
    (-308.13518, 0.5, None),
    (1603.53579, 18.590243, 1.508379),  # 25
    (-647.5166, 0.5, None),
    (319.9095, 21.850221, 1.508379),
    (INF, 0.5, None),
    (189.11116, 29.678177, 1.508379),
    (-1305.76416, 0.5, None),  # 30
    (INF, 15.0, 1.508379),
    (284.58304, 8.252965, None),
    (INF, 12.5, 1.508379),
    (132.54704, 23.813045, None),
    (-181.48826, 12.5, 1.508379),  # 35
    (185.73563, 27.365292, None),
    (-120.28443, 12.5, 1.508379),
    (INF, 16.948283, None),
    (-289.66928, 19.62677, 1.508379),
    (-167.05438, 18.247935, None),  # 40
    (INF, 16.746374, None),
    (-2544.99909, 25.778251, 1.508379),
    (-275.55398, 0.500101, None),
    (2620.83004, 37.0, 1.508379),
    (-259.57582, 0.5, None),  # 45
    (356.94647, 18.0, 1.508379),
    (225.51496, 9.132565, None),
    (325.19248, 37.859082, 1.508379),
    (-484.35641, 0.5, None),
    (146.81336, 42.495143, 1.508379),  # 50
    (551.59386, 0.5, None),
    (119.86933, 26.207416, 1.508379),
    (172.25963, 0.5, None),
    (129.87879, 18.002139, 1.508379),
    (144.60889, 18.080609, None),  # 55
    (387.53161, 12.859402, 1.508379),
    (64.84873, 12.234875, None),
    (124.95076, 22.804725, 1.508379),
    (-908.62073, 5.111518, None),
    (INF, 10.0, 1.508379),  # 60
    (73.53635, 0.5, None),
    (52.54759, 27.183222, 1.508379),
    (INF, 16.999911, None),  # 63
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969803A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))

"""US12669682B2/embodiment-4: camera lens, 6 elements, 11.79 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10000.0
STOP = 1
EPD = 11.79 / 1.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.598, None),  # 1: stop
    (3.8055, 1.984, (1.526, 70.4)),
    (33.9274, 0.051, None),
    (4.5788, 0.509, (1.639, 23.5)),
    (2.4732, 0.662, None),  # 5
    (5.3182, 0.702, (1.566, 37.4)),
    (6.1877, 0.212, None),
    (INF, 0.416, None),
    (13.3333, 0.694, (1.562, 44.6)),
    (-30.7059, -0.509, None),  # 10
    (INF, 1.26, None),
    (-1.5426, 0.437, (1.534, 56)),
    (-2.0154, -0.31, None),
    (INF, 0.37, None),
    (4.1915, 0.672, (1.544, 56)),  # 15
    (5.2841, 4.612, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.667, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.214085, 3.54980106e-04, 3.33825511e-04, -2.09201886e-04, 8.27257492e-05, -2.04098395e-05, 3.27756838e-06, -3.34954539e-07, 2.00590525e-08, -5.63764128e-10, 2.19122134e-12, 0.0, 0.0),
    3: (98.6432, -7.24269467e-03, 2.0067749e-02, -2.05174201e-02, 1.28575883e-02, -5.42383181e-03, 1.5934441e-03, -3.30319078e-04, 4.81473209e-05, -4.82707547e-06, 3.16715202e-07, -1.22351658e-08, 2.10841666e-10),
    4: (-0.432863, -2.75003495e-02, 2.55879086e-02, -2.41391933e-02, 1.57415221e-02, -7.09115851e-03, 2.24294852e-03, -5.03692492e-04, 8.00909625e-05, -8.82408913e-06, 6.40729363e-07, -2.75635969e-08, 5.31710969e-10),
    5: (-0.241004, -2.89833486e-02, 5.40212147e-03, -1.82841935e-04, -1.70864002e-03, 1.49764532e-03, -7.0662049e-04, 2.01239362e-04, -3.51919861e-05, 3.6601108e-06, -2.03467206e-07, 4.46184749e-09, 0.0),
    6: (-0.167321, -9.94212543e-03, 1.22555649e-03, -2.44818966e-03, 2.73787956e-03, -1.55421707e-03, 5.54663022e-04, -1.38330639e-04, 2.4151574e-05, -2.76007455e-06, 1.83038534e-07, -5.31708613e-09, 0.0),
    7: (-11.0326, -4.76885434e-03, -1.19982638e-02, 1.31547146e-02, -9.44008478e-03, 4.83319505e-03, -1.68294319e-03, 3.78164361e-04, -5.19138834e-05, 3.93849807e-06, -1.25992989e-07, 0.0, 0.0),
    9: (-4.82603, -1.29574695e-02, -2.88585838e-03, -2.75023371e-03, 3.31756891e-03, -1.22520309e-03, 1.49432698e-04, 1.6761593e-05, -6.09512268e-06, 4.45887369e-07, 0.0, 0.0, 0.0),
    10: (-7.72496, -1.60006023e-02, 9.42971398e-03, -2.68738459e-02, 3.0489129e-02, -2.05277786e-02, 9.25275494e-03, -2.88439775e-03, 6.11741674e-04, -8.36518513e-05, 6.60826988e-06, -2.28090196e-07, 0.0),
    12: (-0.998044, 1.09982393e-01, -1.62799992e-01, 1.62139905e-01, -1.07530261e-01, 5.31257916e-02, -2.06517882e-02, 6.21847995e-03, -1.38361112e-03, 2.16425225e-04, -2.24412981e-05, 1.39072841e-06, -3.92830632e-08),
    13: (-1.03616, 6.50380214e-02, -1.28159766e-01, 1.44452276e-01, -9.56870695e-02, 4.32681689e-02, -1.43168097e-02, 3.5211055e-03, -6.31289476e-04, 7.92037481e-05, -6.5238829e-06, 3.1465724e-07, -6.69956483e-09),
    15: (0.0284637, -6.36813542e-02, -1.16106055e-02, 4.398769e-02, -3.53804377e-02, 1.64109322e-02, -5.07596315e-03, 1.09247041e-03, -1.64293446e-04, 1.69071287e-05, -1.13215355e-06, 4.43471628e-08, -7.69353659e-10),
    16: (-0.246509, -5.10671606e-02, 2.31214049e-02, -1.39587725e-02, 8.13914902e-03, -3.58597191e-03, 1.09565281e-03, -2.3032549e-04, 3.32862016e-05, -3.25442764e-06, 2.05853619e-07, -7.60562851e-09, 1.24639212e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 12, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12669682B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

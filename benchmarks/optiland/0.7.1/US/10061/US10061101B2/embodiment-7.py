"""Wide-angle lens, 6 elements, 0.69 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.035  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.3644, -0.098526, 0.022946, -0.023849, -0.039818, 0.039042, 2.6296e-12),
    3: (0.0, -0.14187, -0.0041235, -0.046921, 0.019824, -8.6189e-05, 0.0),
    4: (-0.5054, 0.4245, -0.67106, 0.1345, -0.074784, -5.7448e-06, 0.0),
    5: (-0.1904, 0.029329, -0.2333, -0.14517, 0.52545, 0.0, 0.0),
    6: (-11.4832, 0.28179, 1.679, -5.832, 19.917, 0.0, 0.0),
    8: (1.4051, 0.028285, -1.9718, 22.19, -77.431, 0.0, 0.0),
    9: (-0.4962, -0.69603, 1.3722, -5.2083, 34.272, 0.0, 0.0),
    10: (0.0315, -0.013575, -3.0536, 8.8446, 24.793, 0.0, 0.0),
    11: (-0.4555, -0.39566, 0.34116, -0.22214, 1.6187, 0.0, 0.0),
    12: (-8.6043, 0.043405, -0.45215, 0.17871, -0.14143, 5.4105e-05, 0.0),
    13: (0.0, 0.36525, -0.85368, 0.56374, -0.17944, 3.6446e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (300.0, 0.3307, 1.586),  # 1
    (0.5157, 0.3986, None),
    (1.2393, 0.3, 1.544),
    (0.9081, 0.0765, None),
    (0.8399, 0.6281, 1.636),  # 5
    (4.0977, 0.2398, None),
    (INF, 0.0353, None),
    (1.4505, 0.6104, 1.544),
    (-0.6172, 0.034, None),
    (-0.6576, 0.3, 1.636),  # 10
    (-2.0059, 0.0896, None),
    (1.0311, 0.4559, 1.544),
    (7.0546, 0.1, None),
    (INF, 0.3, 1.517),
    (INF, 0.4878, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US10061101B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))

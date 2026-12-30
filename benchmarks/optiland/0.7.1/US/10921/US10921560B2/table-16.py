"""Wide-angle lens, 5 elements, 2.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.5068, -0.028577, 0.55611, -5.2625, 30.213, -108.11, 242.08, -329.48, 248.76, -80.307),
    2: (-67.0297, 0.21131, -0.52761, 0.36905, 9.0052, -71.873, 266.62, -549.91, 599.59, -271.39),
    3: (34.247, -0.19985, -0.042155, -1.0958, 9.9352, -43.212, 87.781, -60.371, -53.316, 72.49),
    4: (-50.5, 0.0086491, -1.8027, 9.4105, -29.826, 61.307, -79.695, 63.056, -27.908, 5.4045),
    5: (48.1764, 0.14731, -1.9525, 8.2934, -22.293, 39.263, -43.932, 29.98, -11.389, 1.8493),
    6: (0.7139, 0.069896, -0.62367, 0.48006, 0.4412, -1.0821, 0.7479, -0.17421, 0.0, 0.0),
    7: (9.4036, 0.17268, -0.34982, -0.65699, 2.1349, -2.0979, 0.90844, -0.098361, -0.050848, 0.013304),
    8: (-3.9188, -0.0052021, 0.18134, -0.89732, 1.5275, -1.2409, 0.55917, -0.14507, 0.020515, -0.0012395),
    9: (-0.0707, 0.23782, -0.91092, 1.6269, -1.6855, 1.0765, -0.42363, 0.10009, -0.013058, 0.00072616),
    10: (-2.499, -0.3128, 0.29106, -0.18857, 0.084367, -0.026291, 0.005629, -0.00078905, 6.4922e-05, -2.3622e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3944, 0.4238, 1.55),  # 1
    (3.4578, 0.3731, None),
    (-4.5919, 0.24, 1.67),
    (INF, 0.0578, None),
    (23.8057, 0.7091, 1.55),  # 5
    (-2.5574, 0.1831, None),
    (-4.5184, 0.4658, 1.55),
    (-0.9562, 0.387, None),
    (-1.8128, 0.3008, 1.55),
    (1.3703, 0.399, None),  # 10
    (INF, 0.11, 1.52),
    (INF, 0.3638, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10921560B2/table-16")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

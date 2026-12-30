"""Miniature camera lens, 7 elements, 4.173 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.30131, -0.00242941, -0.024578672, 0.005817617, 0.000132864, -0.000571392, -0.000678298, 0.000266764),
    2: (-3.0266, 0.061782653, -0.42242456, 0.6483774, -0.4665856, 0.10770432, 0.047546368, -0.024307302),
    3: (-7.2295, 0.1022732, -0.6211805, 0.91047655, -0.663552, 0.1993728, 0.01327104, -0.018992333),
    4: (1.5255, 0.082941211, -0.48421548, 0.41830619, -0.1795072, 0.003319808, -0.003745382, 0.004908646),
    5: (3.0177, 0.08266837, -0.20134217, 0.1155661, -0.0630272, -0.00053801, 0.008137114, -0.001527972),
    6: (-76.534, -0.007107173, -0.046494906, 0.11875719, -0.1732608, 0.05609472, 0.042098688, -0.030005658),
    7: (44.964, -0.12502934, 0.051328087, 0.018526496, -0.01407488, -0.0283648, 0.012099584, 0.010040115),
    8: (0.51802, -0.089545232, 0.062785378, -0.009595433, 0.003920384, -0.001767014, -0.01482752, 0.022062694),
    9: (-4955700000000.0, -0.04201657, -0.025951331, 0.00028928, -0.004442624, -0.00076841, 0.00072917, -0.00081068),
    10: (0.67404, -0.057500869, -0.004802602, 0.007208189, -0.002042368, 0.000412672, -1.55e-05, -3.38e-05),
    11: (0.035857, -0.086563033, -0.000406406, 0.000422087, 0.000269722, -9.78e-06, 3.31e-06, -3.07e-06),
    12: (0.11491, -0.046128716, -0.010764035, 0.004759944, -0.000874496, 6.99e-05, 1.11e-06, -4.29e-07),
    13: (-0.29805, -0.16738378, 0.043404016, -0.004292846, -1.04e-05, 1.1e-05, 2e-07, 9.54e-08),
    14: (-7.0477, -0.073004617, 0.014497842, -0.002142339, 0.00015063, 2.36e-05, -5.53e-06, 2.89e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.856, 0.531, 1.5346),  # 1
    (3.772, 0.133, None),
    (2.479, 0.237, 1.6598),
    (2.045, 0.054, None),
    (2.869, 0.342, 1.5346),  # 5
    (5.043, 0.324, None),
    (-10.959, 0.268, 1.6355),
    (-2.877, 0.025, None),
    (1106.185, 0.443, 1.8513),
    (4.864, 0.362, None),  # 10
    (2.216, 0.499, 1.5346),
    (2.867195, 0.658, None),
    (4.052064, 0.529, 1.6355),
    (1.73171, 0.219, None),
    (INF, 0.21, 1.5168),  # 15
    (INF, 0.214, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10509204B2/embodiment-2")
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

"""Miniature camera lens, 5 elements, 8.07 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 2.87725

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0030991, -0.00022669, 0.00045942, -0.0015944, 0.0024418, -0.0019329, 0.00081296, -0.00014332, -2.5829e-06, 3.3488e-06),
    3: (-116.67, 0.011772, 0.052252, -0.15099, 0.24818, -0.25312, 0.16202, -0.06307, 0.013629, -0.0012553),
    4: (-42.159, -0.0043967, 0.074606, -0.16234, 0.30346, -0.38186, 0.30607, -0.15006, 0.040653, -0.0046482),
    5: (1.6852, -0.1182, 0.22399, -0.71579, 1.9974, -3.6233, 4.1546, -2.9126, 1.1384, -0.19184),
    6: (11.184, 0.040867, 0.05138, -0.0032294, -0.045168, 0.11298, -0.13625, 0.089226, -0.03059, 0.0042323),
    7: (5552.7, 0.066187, 0.035003, 0.035623, -0.17131, 0.33306, -0.36726, 0.23206, -0.077537, 0.010456),
    8: (-3.1873, -0.028347, 0.051045, -0.076882, 0.058419, -0.026289, 0.0072359, -0.001201, 0.00011147, -4.4846e-06),
    9: (1.2469, -0.095037, 0.1286, -0.10326, 0.049422, -0.014892, 0.0028347, -0.00032607, 2.0323e-05, -5.0662e-07),
    10: (1.7379, -0.19694, 0.16766, -0.077141, 0.019118, -0.0020846, -6.957e-05, 4.3418e-05, -4.259e-06, 1.4152e-07),
    11: (-2300400.0, -0.1021, 0.043814, -0.0023342, -0.0060401, 0.0028405, -0.00063803, 8.0621e-05, -5.5168e-06, 1.5992e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.992, 0.501, 1.5444),  # 1
    (INF, 0.69, 1.5444),  # 2: stop
    (-25.974, 0.166, None),
    (4.516, 0.261, 1.67),
    (1.981, 0.546, None),  # 5
    (-11.054, 0.314, 1.5444),
    (-109.262, 2.112, None),
    (-4.536, 0.742, 1.67),
    (-3.643, 0.07, None),
    (-5.007, 0.416, 1.5444),  # 10
    (-124.156, 0.295, None),
    (INF, 0.248, 1.5168),
    (INF, 0.85, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12222471B2/table-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=13.78)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

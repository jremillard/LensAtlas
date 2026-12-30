"""Miniature camera lens, 6 elements, 8.51 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 3.87846

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, 0.0001192192, -0.001563103, 0.0009362656, -0.0001838251, -1.639803e-06, -8.736075e-06, 3.764946e-06, 2.799662e-07, -1.376557e-07),
    3: (0.0, -0.1145982, 0.3220774, -0.3933747, 0.2995419, -0.1533414, 0.0538538, -0.01257133, 0.0017564, -0.0001105052),
    4: (0.0, -0.2235091, 0.5545719, -0.6567731, 0.472807, -0.2207453, 0.07248794, -0.017924, 0.003111794, -0.0002663899),
    5: (0.0, -0.1530396, 0.4094286, -0.4252277, 0.1670171, 0.1804456, -0.3557961, 0.3053879, -0.1382934, 0.0257784),
    6: (0.0, -0.1672962, 0.4750172, -0.6542748, 0.6739575, -0.5423778, 0.4046197, -0.2347787, 0.07558076, -0.009419883),
    7: (0.0, -0.2568779, 0.6123067, -1.248318, 2.468468, -3.84836, 4.254893, -2.943266, 1.094063, -0.1642351),
    8: (0.0, -0.101895, 0.0241932, 0.4829894, -1.911373, 4.387173, -6.190039, 5.291223, -2.525306, 0.5144859),
    9: (0.0, -0.05675767, 0.3165572, -1.455462, 5.095359, -11.22063, 15.59049, -13.19658, 6.187461, -1.225051),
    10: (0.0, 0.006866677, -0.07275504, 0.1018317, -0.07943904, 0.04074116, -0.01307089, 0.002484084, -0.0002550127, 1.089299e-05),
    11: (-1.0, -0.04391606, 0.02730147, -0.05332272, 0.05496099, -0.0309084, 0.009907116, -0.001753985, 0.0001529955, -4.692569e-06),
    12: (-1.0, -0.0839237, 0.1059527, -0.1166082, 0.0792854, -0.03273086, 0.007874456, -0.000996751, 4.912315e-05, 3.204726e-07),
    13: (0.0, -0.07172579, 0.06227615, -0.0451742, 0.02214168, -0.007312253, 0.00162668, -0.0002427388, 2.276763e-05, -1.008769e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.8904, None),  # 1
    (2.1959, 1.5134, 1.544),
    (-17.417, 0.0798, None),
    (8.6586, 0.3, 1.671),
    (3.3113, 0.3843, None),  # 5
    (4.1265, 0.2773, 1.535),
    (2.0526, 0.4061, None),
    (2.4856, 0.3712, 1.671),
    (2.3841, 1.7086, None),
    (-3.626, 0.4378, 1.535),  # 10
    (INF, 0.1964, None),
    (INF, 0.843, 1.671),
    (-5.638, 0.3, None),
    (INF, 0.21, 1.517),
    (INF, 0.4682, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11828919B2/example-1")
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
lens = build(ROWS, angle=16.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

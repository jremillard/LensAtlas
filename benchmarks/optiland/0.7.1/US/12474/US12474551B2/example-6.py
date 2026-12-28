"""US12474551B2/example-6: camera lens, 11 elements, 29.251 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 29.251 / 2.9
HALF_FIELD = 25.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.65563, 1.0, (1.51633, 64.06)),  # 1
    (8.94853, 2.633, None),
    (-25.65871, 0.81, (1.56888, 62.96)),
    (-95.23897, 0.5, None),
    (25.62963, 2.092, (1.963, 24.11)),  # 5
    (-262.05142, 2.26, None),
    (INF, 1.5, None),  # 7: stop
    (91.28771, 3.395, (1.497, 81.54)),
    (-15.15289, 2.789, None),
    (-10.00099, 1.0, (1.76182, 26.52)),  # 10
    (32.25006, 4.496, (1.53775, 74.7)),
    (-18.10424, 0.955, None),
    (43.48898, 5.168, (1.6935, 53.18)),
    (-13.99085, 2.0, None),
    (116.56839, 1.941, (1.98613, 16.48)),  # 15
    (-51.78595, 0.501, None),
    (-55.9932, 1.688, (1.53172, 48.85)),
    (-30.04819, 0.85, (1.95375, 32.32)),
    (16.59192, 13.13, None),
    (-1096.52108, 4.922, (1.58313, 59.38)),  # 20
    (-27.93668, 16.409, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.078, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 3.5721666e-05, 0.0, -4.4782599e-06, 0.0, 5.8683211e-08, 0.0, 2.6091019e-09, 0.0, -1.176718e-10, 0.0, 1.629588e-12, 0.0, -6.9679115e-15, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -2.3772998e-05, 0.0, -5.4614146e-06, 0.0, -4.3860468e-08, 0.0, 1.0885434e-08, 0.0, -4.3971042e-10, 0.0, 7.2655228e-12, 0.0, -4.4889624e-14, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -2.7424663e-05, 0.0, -6.1746262e-08, 0.0, 2.9791638e-09, 0.0, -5.7675988e-11, 0.0, 5.0174857e-14, 0.0, 8.6868361e-15, 0.0, -6.9305614e-17, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 5.1745374e-05, 0.0, -2.4984173e-08, 0.0, 2.1310461e-09, 0.0, -4.165935e-11, 0.0, 2.4840486e-13, 0.0, 3.3050971e-15, 0.0, -3.6176482e-17, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 2.0455267e-05, 5.3107426e-07, 7.8950982e-08, -8.5116085e-09, 2.8338325e-10, 1.4660928e-11, -6.0191945e-13, -6.3063602e-14, 3.7470555e-15, -4.1136064e-16, -1.2186689e-16, -3.3380469e-18, 1.3120292e-19, 3.4609237e-20, 6.4513986e-21, 7.7468012e-22, -7.5394013e-23),
    21: (0.0, 1.302699e-05, 2.1150546e-06, -8.5152482e-08, -1.1211141e-08, 8.7783067e-10, 3.2300887e-11, 1.3058032e-12, -1.8476174e-13, -1.0328949e-14, -1.6089639e-15, -2.2880847e-17, -2.3576898e-18, 8.50418e-19, 1.1330521e-20, 1.5810451e-21, 2.06778e-22, -1.8348151e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12474551B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

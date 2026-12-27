"""US12800891B2/table-1: camera lens, 21 elements, 72.066 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16  # not given in the patent
EPD = 72.066 / 2.91
HALF_FIELD = 16.3157

ROWS = [  # radius, thickness, (index, Abbe number)
    (155.5198, 1.5, (1.8061, 33.27)),  # 1
    (83.6531, 7.1965, (1.497, 81.61)),
    (-1844.7834, 0.2, None),
    (73.3988, 6.9834, (1.437, 95.1)),
    (461.0825, 2.0014, None),  # 5
    (47.5905, 4.6723, (1.85883, 30)),
    (579.8823, 0.7769, None),
    (195.9849, 1.2, (1.755, 52.32)),
    (23.4952, 5.8813, None),
    (952.5687, 1.0, (1.72916, 54.67)),  # 10
    (54.2303, 0.2, None),
    (33.1087, 3.6676, (1.84666, 23.78)),
    (92.4947, 3.7917, None),
    (-42.622, 1.0, (2.00069, 25.46)),
    (-206.1433, 27.1298, None),  # 15
    (INF, 1.0, None),  # 16: stop
    (38.511, 4.9076, (1.7433, 49.22)),
    (745.9337, 0.9873, None),
    (44.9383, 1.0, (2.00069, 25.46)),
    (20.7729, 6.9899, (1.59282, 68.62)),  # 20
    (320.7119, 3.1443, None),
    (-110.539, 0.9, (1.61266, 44.46)),
    (26.197, 3.2065, (1.85451, 25.15)),
    (46.4599, 1.35, None),
    (43.7334, 8.0145, (1.59282, 68.62)),  # 25
    (-23.4024, 1.1, (1.8707, 40.73)),
    (876.6337, 1.5574, None),
    (68.9746, 4.7794, (1.85108, 40.12)),
    (-46.2047, 5.1074, None),
    (1529.6006, 2.3821, (1.92286, 20.88)),  # 30
    (-77.7371, 0.8, (1.72916, 54.67)),
    (31.7386, 14.5385, None),
    (107.0583, 4.9111, (1.58313, 59.46)),
    (-62.381, 15.4427, None),
    (-22.0, 0.2, (1.5361, 41.21)),  # 35
    (-24.0197, 1.7, (1.90366, 31.31)),
    (-49.68, 17.2805, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, -6.97969e-06, -2.19527e-09, 1.07027e-11, -4.77707e-14),
    29: (0.0, 2.77578e-07, -6.55276e-09, 9.34354e-12, -4.50201e-14),
    33: (0.0, 7.58265e-06, -7.72695e-09, 8.97112e-11, -1.49928e-13),
    34: (0.0, 4.65516e-06, -1.27998e-08, 1.10482e-10, -2.0207e-13),
    35: (0.0, 1.14513e-05, 1.2741e-09, 6.82309e-11, -1.12878e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12800891B2/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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

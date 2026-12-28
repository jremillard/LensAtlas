"""US9291878B2/embodiment-2: camera lens, 14 elements, 41.651 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 41.651 / 1.24
HALF_FIELD = 14.7084

ROWS = [  # radius, thickness, (index, Abbe number)
    (77.2411, 7.861, (2.00069, 25.5)),  # 1
    (-454.064, 0.4, None),
    (23.5, 4.0805, (1.91082, 35.2)),
    (26.0837, 3.2864, None),
    (94.7344, 0.85, (1.71736, 29.5)),  # 5
    (21.2381, 7.3181, None),
    (-39.8154, 0.85, (1.74077, 27.8)),
    (30.6273, 6.3905, (1.72916, 54.7)),
    (-44.5194, 2.4192, None),
    (-22.7394, 0.85, (1.738, 32.3)),  # 10
    (-1257.0165, 5.2801, (1.91082, 35.2)),
    (-30.2905, 0.7, None),
    (INF, 1.2, None),  # 13: stop
    (34.6515, 5.0354, (1.7701, 49.7)),
    (-258.0934, 1.7146, None),  # 15
    (526.4193, 0.8, (1.64769, 33.8)),
    (24.441, 7.1539, None),
    (21.8726, 2.4174, (1.497, 81.6)),
    (26.4049, 2.5486, None),
    (32.2448, 3.28, (1.7701, 49.7)),  # 20
    (334.0803, 0.6926, None),
    (51.6987, 0.8, (1.58144, 40.9)),
    (20.0407, 3.1448, None),
    (44.7317, 5.5182, (1.91082, 35.2)),
    (-28.1, 0.9, (1.72047, 34.7)),  # 25
    (175.0114, 14.7085, None),
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    14: (-1.21441, 1.69261e-06, -2.97759e-10, -1.18197e-11, 1.53249e-13, -8.86678e-16, 2.69151e-18, -3.39814e-21),
    20: (-0.700895, 3.7304e-07, -2.5157e-10, -8.48385e-11, 2.42112e-12, -2.98471e-14, 1.53718e-16, -2.79807e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9291878B2/embodiment-2")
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

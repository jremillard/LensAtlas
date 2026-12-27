"""US9256059B2/example-3: camera lens, 18 elements, 18.5 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 18.5 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.7, 2.29, (1.72916, 54.67)),  # 1
    (22.554, 5.87, None),
    (41.654, 0.08, (1.514, 53)),
    (31.079, 1.8, (1.72916, 54.67)),
    (20.06, 7.48, None),  # 5
    (185.198, 2.8, (1.8042, 46.5)),
    (27.947, 0.08, (1.514, 53)),
    (23.102, 7.04, None),
    (40.53, 5.29, (1.68893, 31.16)),
    (-214.872, 26.65, None),  # 10
    (36.851, 1.03, (1.80518, 25.46)),
    (24.227, 0.01, (1.514, 42.8)),
    (24.227, 4.83, (1.64769, 33.84)),
    (252.802, 6.02, None),
    (INF, 1.9, None),  # 15: stop
    (21.433, 7.21, (1.497, 81.61)),
    (-28.12, 0.01, (1.514, 42.8)),
    (-28.12, 1.4, (1.72916, 54.67)),
    (-363.927, 1.0, None),
    (30.96, 1.55, (1.83481, 42.71)),  # 20
    (12.048, 0.01, (1.514, 42.8)),
    (12.048, 7.17, (1.497, 81.61)),
    (-19.165, 0.01, (1.514, 42.8)),
    (-19.165, 2.0, (1.67293, 55.04)),
    (46.395, 1.41, None),  # 25
    (1001.959, 4.06, (1.58313, 59.39)),
    (-26.005, 37.7, None),
    (INF, 1.9, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (2.575, 9.77e-06, -7.84e-09, 9.28e-12, -4.014e-14, -2.952e-17, -9.759e-21),
    8: (-5.577, 4.396e-05, -1.562e-07, 2.102e-10, -2.057e-13, 1.792e-17, -9.759e-21),
    26: (0.0, 1.808e-05, 3.577e-07, -8.15e-10, 2.178e-11, 0.0, 0.0),
    27: (-13.787, -7.676e-05, 1.055e-06, -7.11e-09, 5.003e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9256059B2/example-3")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))

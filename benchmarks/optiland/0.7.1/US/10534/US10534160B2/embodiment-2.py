"""US10534160B2/embodiment-2: miniature camera lens, 6 elements, 4.211 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.211 / 2.2
HALF_FIELD = 42.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.885, 0.668, (1.5439, 55.95)),
    (5.968, 0.057, None),
    (6.101, 0.25, (1.902, 25.1)),
    (3.586, 0.305, None),  # 5
    (-38.18, 0.502, (1.5439, 55.95)),
    (-3.827, 0.329, None),
    (-4.906, 0.162, (1.6355, 23.97)),
    (-7.597, 0.333, None),
    (3.032, 0.424, (1.713, 53.87)),  # 10
    (-350.442, 0.781, None),
    (-1.267, 0.2, (1.5352, 56.12)),
    (-12.221, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.439, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.17444, 1.4174e-02, -1.0411e-02, -4.738e-03, 1.5169e-02, -4.2722e-03, 4.6304e-03, -7.3184e-03),
    3: (16.951, -1.4594e-01, 1.1394e-01, -2.5379e-02, -2.6542e-02, 1.5367e-02, 8.9443e-03, -8.7633e-03),
    4: (20.372, -1.5837e-01, 1.5964e-01, -6.2585e-02, -2.3472e-02, 1.0419e-02, 1.1706e-02, -4.5965e-03),
    5: (5.0514, -5.5237e-02, 8.6136e-02, -2.8666e-02, 8.6383e-03, -4.1696e-02, 4.035e-02, -1.042e-02),
    6: (0.0, -6.1082e-02, 2.6061e-03, 2.4468e-03, -9.2874e-03, 2.4426e-02, -2.9362e-02, 1.4995e-02),
    7: (2.5737, -7.5754e-02, -1.5093e-02, 4.0528e-03, 2.0131e-03, -1.405e-02, 9.2651e-03, -1.8863e-03),
    8: (-54.61, -1.24e-01, 7.0175e-02, -1.4207e-02, -1.2497e-04, 2.5278e-03, -1.2734e-03, 1.4936e-04),
    9: (-4.2555, -1.2244e-01, 6.0875e-02, -8.2549e-04, -2.1349e-03, -3.4032e-04, 1.1489e-04, 2.9988e-06),
    10: (-0.81142, -5.8792e-02, -6.1847e-04, -5.5988e-04, -9.5823e-04, 5.8211e-04, -1.8804e-04, 2.5167e-05),
    11: (-38370.0, 2.9057e-02, -3.191e-02, 8.9993e-03, -1.5479e-03, 1.7892e-04, -1.579e-05, 8.6621e-07),
    12: (-1.6707, 2.1779e-02, -1.5665e-02, 5.8275e-03, -9.8789e-04, 9.0118e-05, -4.1724e-06, 9.0572e-08),
    13: (-328.6, 6.272e-03, -8.3246e-03, 2.6419e-03, -5.1221e-04, 5.2698e-05, -2.6629e-06, 5.7878e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10534160B2/embodiment-2")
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

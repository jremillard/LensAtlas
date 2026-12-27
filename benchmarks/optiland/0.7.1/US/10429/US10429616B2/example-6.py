"""US10429616B2/example-6: miniature camera lens, 5 elements, 3.9 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 2.08
HALF_FIELD = 39.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2525, None),  # 1: stop
    (1.55094, 0.61911, (1.544, 55.86)),
    (31.47724, 0.023, None),
    (13.90587, 0.24, (1.65, 21.54)),
    (3.06875, 0.37703, None),  # 5
    (39.48103, 0.4424, (1.535, 55.66)),
    (-200.0, 0.42408, None),
    (-26.43857, 0.69375, (1.535, 55.66)),
    (-1.17965, 0.20959, None),
    (-2.86274, 0.525, (1.535, 55.66)),  # 10
    (1.51311, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.3863, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.004551814, 1.163852e-02, -7.205089e-02, 1.221111e-01, -9.37366e-02, 0.0, 0.0, 0.0),
    3: (0.0, -1.690376e-01, 5.894191e-01, -8.2606e-01, 3.463443e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.536986e-01, 6.706061e-01, -8.672882e-01, 3.311791e-01, 4.549225e-02, 0.0, 0.0),
    5: (-2.977431, 2.133798e-02, 1.259507e-01, 4.304131e-02, -2.196317e-01, 1.741218e-01, 0.0, 0.0),
    6: (0.0, -1.385817e-01, 2.076564e-02, 2.921734e-02, -1.111677e-01, 1.166781e-01, 0.0, 0.0),
    7: (0.0, -1.088849e-01, -5.781347e-02, 1.045777e-01, -1.204996e-01, 6.144469e-02, 0.0, 0.0),
    8: (0.0, 5.419926e-03, -1.0949e-01, 1.379961e-01, -1.31042e-01, 6.618553e-02, -1.812554e-02, 2.40629e-03),
    9: (-4.702861, -5.816745e-02, 3.407963e-03, 4.975721e-02, -4.380366e-02, 1.891058e-02, -4.245194e-03, 3.81016e-04),
    10: (0.0, -1.203187e-01, 5.697847e-02, 7.028175e-04, -3.938325e-03, 7.243201e-04, -3.817594e-05, -4.018426e-07),
    11: (-11.43394, -8.693692e-02, 4.321121e-02, -1.657845e-02, 4.169528e-03, -6.674981e-04, 6.031307e-05, -2.281015e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10429616B2/example-6")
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

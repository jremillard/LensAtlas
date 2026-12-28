"""US8917457B2/example-1: miniature camera lens, 5 elements, 4.295 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 4.295 / 2.45
HALF_FIELD = 34.454

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.512, 0.532, (1.5447, 56.15)),  # 1
    (-96.043, 0.14, None),
    (INF, -0.033, None),  # 3: stop
    (3.548, 0.1, (1.632, 23.41)),
    (1.563, 0.95, None),  # 5
    (2.2, 0.2, (1.5447, 56.15)),
    (1.88, 0.229, None),
    (-16.896, 0.689, (1.54577, 44.11)),
    (-2.043, 0.667, None),
    (4.902, 0.35, (1.53048, 55.72)),  # 10
    (1.374, 0.512, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.093784, -6.5748e-03, 1.0845e-02, -1.9588e-02, 1.1876e-02, 0.0, 0.0, 0.0),
    2: (-50.0, 6.7283e-02, -6.4351e-02, 5.07e-02, -1.5895e-02, 0.0, 0.0, 0.0),
    4: (-4.3891, 1.629e-02, 2.546e-02, -1.7945e-02, 6.0302e-03, -7.8364e-03, 0.0, 0.0),
    5: (-3.176, 5.9008e-02, 9.6928e-02, -4.8324e-02, -3.3744e-02, 6.7187e-02, 0.0, 0.0),
    6: (-7.7945, -6.6004e-02, -6.9701e-03, -5.303e-04, -2.191e-03, -1.0291e-04, 0.0, 0.0),
    7: (-6.0247, -4.0797e-02, -6.7097e-03, 9.1789e-04, 4.2384e-04, -3.2256e-04, 0.0, 0.0),
    8: (-1086.4, -1.0293e-02, 8.1179e-03, 2.6376e-03, -8.4786e-04, -4.794e-05, 0.0, 0.0),
    9: (-8.0551, -8.1475e-02, 5.5778e-02, -3.2822e-02, 1.6883e-02, -3.4128e-03, -3.8362e-05, 5.4534e-05),
    10: (-234.65, -1.8893e-01, 6.8964e-02, -9.2218e-03, -3.4737e-04, 1.2536e-04, 1.5752e-06, 0.0),
    11: (-8.8817, -8.8437e-02, 2.7893e-02, -7.0892e-03, 1.2512e-03, -1.4933e-04, 8.3337e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917457B2/example-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US8917457B2/example-9: miniature camera lens, 5 elements, 4.086 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.086 / 2.4
HALF_FIELD = 35.879

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.057, None),  # 1: stop
    (1.921, 0.469, (1.5447, 56.15)),
    (-34.673, 0.05, None),
    (2.652, 0.254, (1.632, 23.41)),
    (1.426, 0.892, None),  # 5
    (3.4, 0.376, (1.5447, 56.15)),
    (2.865, 0.433, None),
    (4.708, 0.573, (1.5447, 56.15)),
    (-3.65, 0.369, None),
    (1.093, 0.305, (1.53048, 55.72)),  # 10
    (0.703, 0.784, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.94072, -1.5178e-02, -3.4382e-02, 3.1922e-02, -3.1223e-02, 0.0, 0.0, 0.0),
    3: (-47.792, -2.7874e-02, 8.1114e-02, -9.4258e-02, 2.7622e-02, 0.0, 0.0, 0.0),
    4: (-13.602, -5.6723e-02, 1.5657e-01, -1.9131e-01, 1.2326e-01, -2.6768e-02, 0.0, 0.0),
    5: (-5.5733, 7.6697e-02, 1.9309e-03, -3.1273e-02, 4.524e-02, -1.5008e-02, 0.0, 0.0),
    6: (-26.51, -6.26e-03, -7.0612e-03, 9.761e-03, -2.8998e-03, 1.7645e-04, 0.0, 0.0),
    7: (-34.007, -1.128e-02, -3.2006e-02, 1.6244e-02, -1.5676e-03, -2.5106e-04, 0.0, 0.0),
    8: (1.2789, -1.9079e-02, 8.1776e-03, -9.2882e-03, -1.4966e-03, 6.8284e-04, 0.0, 0.0),
    9: (-14.28, -2.0035e-02, 5.2674e-02, -3.5919e-02, 9.292e-03, -1.4655e-03, 1.9167e-04, -1.1978e-05),
    10: (-7.6414, -2.0633e-01, 7.3595e-02, -1.1247e-02, 2.7261e-04, 1.1472e-04, -9.0823e-06, 0.0),
    11: (-3.7733, -1.2702e-01, 4.7967e-02, -1.1727e-02, 1.7552e-03, -1.5132e-04, 5.7473e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917457B2/example-9")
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

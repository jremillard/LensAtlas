"""US7755854B2/example-5: miniature camera lens, 4 elements, 4.72 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.72 / 2.88
HALF_FIELD = 31.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (3.822, 1.06, (1.5318, 56)),
    (-2.071, 0.1, None),
    (-29.044, 0.63, (1.583, 30)),
    (2.04, 0.68, None),  # 5
    (-7.149, 1.26, (1.5318, 56)),
    (-1.227, 0.38, None),
    (-7.023, 0.68, (1.5318, 56)),
    (1.627, 0.6, None),
    (INF, 0.1, (1.51633, 64.1)),  # 10
    (INF, 0.662063, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.4949, -2.7265e-02, -8.0901e-03, -1.8398e-02, 0.0, 0.0),
    3: (1.2544, 1.9408e-02, -3.1462e-03, -1.2257e-03, 0.0, 0.0),
    4: (-30.0, -4.211e-02, 2.6408e-02, -6.5263e-03, 0.0, 0.0),
    5: (-1.3795, -4.0606e-02, 3.2862e-02, -8.6644e-03, 5.3612e-04, 0.0),
    6: (12.365, 8.7935e-04, -4.2756e-03, 8.6776e-03, -1.3188e-03, 0.0),
    7: (-3.1998, -5.8806e-02, 2.0091e-02, -5.2578e-03, 1.4915e-03, -1.0283e-04),
    8: (10.446, -5.2947e-02, 2.0092e-02, -1.2725e-03, -6.685e-04, 1.1134e-04),
    9: (-8.5214, -5.1091e-02, 1.4225e-02, -2.6284e-03, 2.4652e-04, -1.0162e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7755854B2/example-5")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US7755854B2/example-12: miniature camera lens, 4 elements, 4 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4 / 2.88
HALF_FIELD = 29.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (1.871, 0.8, (1.5318, 56)),
    (-2.598, 0.05, None),
    (1439.436, 0.4, (1.583, 30)),
    (1.565, 0.5, None),  # 5
    (-9.869, 0.8, (1.5318, 56)),
    (-1.685, 0.37, None),
    (-57.384, 0.77, (1.5318, 56)),
    (1.775, 0.4, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.216222, -1.76276e-02, -1.13146e-02, -2.78349e-02, 0.0, 0.0),
    3: (4.4271, 1.20064e-01, -9.62069e-02, 3.44467e-02, 0.0, 0.0),
    4: (-30.0, -1.39393e-02, 2.06359e-02, -1.20054e-02, 0.0, 0.0),
    5: (-3.86511, 4.10207e-03, 1.01326e-01, -4.00175e-02, 3.38549e-03, 0.0),
    6: (11.42, -4.01998e-03, -3.94345e-02, 9.48913e-02, -3.52751e-02, 0.0),
    7: (-2.53652, -8.44568e-02, 4.89645e-02, -1.66288e-02, 3.04939e-02, -1.02838e-02),
    8: (30.0, -2.70325e-01, 1.36067e-01, -1.60495e-02, -1.0076e-02, 2.93549e-03),
    9: (-9.13345, -1.16656e-01, 4.27449e-02, -1.18055e-02, 1.69996e-03, -1.13271e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7755854B2/example-12")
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

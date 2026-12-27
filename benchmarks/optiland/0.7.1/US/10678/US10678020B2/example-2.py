"""US10678020B2/example-2: miniature camera lens, 6 elements, 4.95 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 4.95 / 2.3
HALF_FIELD = 18.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.7664, 0.9459, (1.544, 55.86)),  # 1
    (-4.6298, 0.04, None),
    (132.2669, 0.207, (1.661, 20.37)),
    (3.6, 0.2, None),  # 4: stop
    (19.4016, 0.353, (1.535, 55.66)),  # 5
    (23.1966, 0.7661, None),
    (-3.0188, 0.2, (1.544, 55.86)),
    (-36.0751, 0.3146, None),
    (14.7226, 0.3929, (1.661, 20.37)),
    (-10.5841, 0.07, None),  # 10
    (-5.1637, 0.4092, (1.535, 55.66)),
    (10.3467, 0.0101, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.8201, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.673981, 2.561807e-02, -1.798525e-03, -6.323963e-03, 6.421201e-03, -2.861167e-03, 3.635463e-04, 1.111327e-04),
    2: (-10.39706, 2.100059e-02, 1.18912e-01, -2.627246e-01, 3.008003e-01, -2.004013e-01, 7.354396e-02, -1.113663e-02),
    3: (0.0, 2.009929e-02, 2.263826e-01, -3.683437e-01, 2.93627e-01, -1.347599e-01, 3.584522e-02, -1.891729e-03),
    4: (-2.25578, 6.863143e-02, 1.88209e-01, -1.136512e-01, -4.112625e-02, -7.526646e-02, 1.138011e-01, 1.217154e-02),
    5: (0.0, 1.223477e-01, 7.878561e-02, -8.61087e-04, -1.525601e-01, 7.357719e-02, 0.0, 0.0),
    6: (0.0, 1.630633e-03, 2.712095e-02, -9.324054e-02, 3.272471e-02, -3.94935e-02, 0.0, 0.0),
    7: (9.445614, -2.453887e-01, 5.011643e-01, -1.955123e-01, -3.622205e-01, 1.446153e-01, 0.0, 0.0),
    8: (98.99756, -3.089982e-01, 5.698387e-01, -3.152821e-02, -4.384057e-01, 2.195515e-01, 0.0, 0.0),
    9: (0.0, -1.509476e-01, -2.994024e-01, 7.929772e-01, -9.766976e-01, 6.151242e-01, -1.493452e-01, 0.0),
    10: (70.29153, -5.823641e-02, -3.057344e-01, 5.116703e-01, -3.924727e-01, 1.538842e-01, -2.21786e-02, 0.0),
    11: (8.042867, -2.144608e-01, 1.610133e-01, 2.495302e-02, -4.645761e-02, 9.289631e-03, 0.0, 0.0),
    12: (45.66465, -2.314762e-01, 2.232291e-01, -1.475843e-01, 5.30966e-02, -8.808473e-03, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10678020B2/example-2")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

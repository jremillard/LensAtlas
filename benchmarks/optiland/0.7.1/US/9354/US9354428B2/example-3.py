"""US9354428B2/example-3: miniature camera lens, 6 elements, 2.94 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.94 / 2.4
HALF_FIELD = 37.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.082, None),  # 1: stop
    (1.5581, 0.418, (1.544, 55.57)),
    (-5.9647, 0.049, None),
    (-11.2988, 0.2, (1.614, 25.58)),
    (-50.0, 0.102, None),  # 5
    (-3.4765, 0.2, (1.614, 25.58)),
    (6.8837, 0.165, None),
    (3.58, 0.328, (1.544, 55.57)),
    (-6.9444, 0.325, None),
    (-1.3072, 0.333, (1.544, 55.57)),  # 10
    (-0.6125, 0.057, None),
    (12.2624, 0.416, (1.535, 56.16)),
    (0.6558, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.541, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-11.86, 3.142e-01, -9.216e-01, 1.681e+00, -3.205e+00, 1.394e+00, -6.872e-01),
    3: (0.0, -1.988e-01, -1.638e-01, -9.117e-01, 3.849e+00, -9.085e+00, 7.637e+00),
    4: (0.0, -9.778e-02, -1.167e-01, 1.251e+00, -9.532e+00, 2.101e+01, -1.454e+01),
    5: (0.0, -5.475e-02, -1.369e-01, 5.169e-01, -4.019e+00, 7.01e+00, -3.518e+00),
    6: (-73.47, -2.938e-01, 1.525e-01, 1.995e+00, -4.73e+00, 3.588e+00, 0.0),
    7: (67.95, -1.197e-01, 3.076e-02, 7.324e-01, -6.269e-01, 3.281e-02, 0.0),
    8: (10.73, -1.825e-01, 1.625e-01, -1.066e+00, 2.551e+00, -2.834e+00, 1.195e+00),
    9: (22.88, -1.005e-01, 3.445e-03, 2.671e-02, 5.356e-02, 0.0, 0.0),
    10: (0.4859, 6.456e-02, 1.066e-01, 3.521e-02, 3.895e-02, 0.0, 0.0),
    11: (-3.855, -1.981e-01, 5.184e-01, -7.372e-01, 6.362e-01, -2.236e-01, 1.019e-02),
    12: (0.0, -9.632e-02, -1.085e-01, 4.16e-02, 7.583e-03, 9.526e-03, -5.265e-03),
    13: (-6.579, -1.318e-01, 6.941e-02, -4.066e-02, 1.521e-02, -3.155e-03, 2.675e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9354428B2/example-3")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

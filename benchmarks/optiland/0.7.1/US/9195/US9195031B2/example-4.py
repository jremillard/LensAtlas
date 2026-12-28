"""US9195031B2/example-4: miniature camera lens, 5 elements, 3.81 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.81 / 2.25
HALF_FIELD = 37.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.245, None),  # 1: stop
    (1.405, 0.638, (1.544, 55.57)),
    (-24.855, 0.034, None),
    (99.0, 0.23, (1.635, 23.97)),
    (2.652, 0.458, None),  # 5
    (27.534, 0.242, (1.635, 23.97)),
    (12.646, 0.247, None),
    (-2.571, 0.685, (1.544, 55.57)),
    (-0.878, 0.345, None),
    (-7.417, 0.285, (1.544, 55.57)),  # 10
    (1.338, 0.26, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.812, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.581, 2.44e-01, -1.873e-01, 1.573e-01, -5.118e-02, -6.348e-02, 0.0),
    3: (0.0, 1.53e-02, 1.616e-03, -2.969e-01, 3.977e-01, -3.108e-01, 1.011e-01),
    4: (0.0, 4.485e-02, -3.43e-02, 1.114e-01, -5.814e-01, 8.082e-01, -3.08e-01),
    5: (6.192, 1.637e-04, 8.551e-02, -2.482e-02, -2.139e-01, 3.053e-01, -3.097e-02),
    6: (0.0, -2.14e-01, -1.196e-01, 2.945e-01, -2.163e-01, 1.234e-02, 0.0),
    7: (76.27, -1.872e-01, -5.371e-02, 1.111e-01, -3.996e-02, 1.1e-02, 0.0),
    8: (1.349, -1.743e-02, 7.802e-02, -1.591e-01, 1.974e-01, -9.809e-02, 1.67e-02),
    9: (-3.355, -1.312e-01, 1.421e-01, -8.525e-02, 4.093e-02, -1.057e-02, 8.015e-04),
    10: (0.0, -3.799e-03, -2.146e-02, 8.612e-03, -6.283e-04, -1.237e-04, 1.543e-05),
    11: (-10.54, -6.337e-02, 1.597e-02, -4.89e-03, 9.913e-04, -1.245e-04, 7.563e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9195031B2/example-4")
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

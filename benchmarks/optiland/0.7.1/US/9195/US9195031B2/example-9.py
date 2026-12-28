"""US9195031B2/example-9: miniature camera lens, 5 elements, 3.41 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.41 / 2.24
HALF_FIELD = 39.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.185, None),  # 1: stop
    (1.5, 0.515, (1.544, 55.57)),
    (-26.135, 0.048, None),
    (10.0, 0.2, (1.635, 23.97)),
    (2.131, 0.314, None),  # 5
    (16.25, 0.437, (1.544, 55.57)),
    (-98.0, 0.333, None),
    (-3.064, 0.488, (1.544, 55.57)),
    (-0.976, 0.386, None),
    (95.749, 0.351, (1.535, 56.16)),  # 10
    (1.138, 0.25, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.647, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.3119, -1.405e-02, -8.208e-03, 7.288e-03, -1.384e-01, 3.279e-01, -4.183e-01),
    3: (0.0, -1.796e-01, 1.022e+00, -2.948e+00, 4.43e+00, -4.534e+00, 2.218e+00),
    4: (0.0, -3.154e-01, 1.597e+00, -4.241e+00, 6.242e+00, -6.28e+00, 3.27e+00),
    5: (-5.65, -9.742e-02, 7.114e-01, -1.372e+00, 1.611e+00, -1.353e+00, 6.675e-01),
    6: (0.0, -1.706e-01, 9.459e-02, -6.499e-02, 2.341e-01, -1.384e-01, 0.0),
    7: (0.0, -1.301e-01, 6.063e-02, -1.455e-01, 1.133e-01, 0.0, 0.0),
    8: (0.0, 4.946e-03, -1.076e-02, -5.601e-03, -2.889e-02, 1.873e-02, 0.0),
    9: (-3.306, -9.362e-02, 8.425e-02, -3.655e-02, 2.845e-02, -1.273e-02, 1.775e-03),
    10: (0.0, -1.456e-01, 3.393e-02, 6.7e-03, -3.665e-03, 5.251e-04, -2.553e-05),
    11: (-6.148, -1.121e-01, 4.744e-02, -1.622e-02, 3.475e-03, -4.245e-04, 2.249e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9195031B2/example-9")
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

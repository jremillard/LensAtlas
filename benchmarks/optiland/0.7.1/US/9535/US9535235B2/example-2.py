"""US9535235B2/example-2: miniature camera lens, 5 elements, 3.05 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.05 / 2
HALF_FIELD = 36.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.219, None),  # 1: stop
    (1.304, 0.47, (1.544, 55.57)),
    (33.081, 0.055, None),
    (5.178, 0.185, (1.635, 23.97)),
    (1.885, 0.317, None),  # 5
    (INF, 0.397, (1.535, 56.16)),
    (INF, 0.268, None),
    (-4.076, 0.399, (1.544, 55.57)),
    (-0.797, 0.05, None),
    (2.54, 0.258, (1.535, 56.16)),  # 10
    (0.888, 0.332, None),
    (-2.171, 0.202, (1.535, 56.16)),
    (-88.093, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.492, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.431, -1.016e-01, 8.903e-02, -8.77e-01, 9.986e-01, 9.41e-01, -2.89e+00),
    3: (0.0, -3.916e-01, 2.164e+00, -7.462e+00, 1.754e+01, -2.541e+01, 1.497e+01),
    4: (0.0, -6.684e-01, 3.741e+00, -1.169e+01, 2.431e+01, -3.322e+01, 2.011e+01),
    5: (-14.09, -1.013e-01, 1.666e+00, -4.07e+00, 6.173e+00, -7.179e+00, 4.51e+00),
    6: (0.0, -2.703e-01, 3.019e-01, -3.316e-01, 9.248e-01, -7.408e-01, 0.0),
    7: (0.0, -2.68e-01, 1.447e-01, -2.566e-01, 2.359e-01, 0.0, 0.0),
    8: (0.0, 3.336e-02, -1.512e-01, 1.434e-02, 5.448e-02, -5.099e-02, 0.0),
    9: (-5.272, -2.024e-01, 2.455e-01, -1.758e-01, 1.31e-01, -5.52e-02, 5.401e-03),
    10: (0.0, -3.903e-01, 1.141e-01, 1.663e-02, -1.117e-02, 1.583e-03, -4.543e-04),
    11: (-8.223, -2.001e-01, 1.024e-01, -4.089e-02, 1.211e-02, -2.867e-03, 3.292e-04),
    12: (0.0, 9.784e-02, -1.582e-02, 1.074e-04, 3.785e-04, 0.0, 0.0),
    13: (0.0, -3.858e-02, 6.108e-03, 8.148e-04, -2.85e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9535235B2/example-2")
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

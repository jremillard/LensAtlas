"""US9354427B2/example-6: miniature camera lens, 6 elements, 3.06 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.06 / 2.2
HALF_FIELD = 37.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.155, None),  # 1: stop
    (1.3625, 0.452, (1.544, 55.57)),
    (-14.0759, 0.048, None),
    (50.5761, 0.19, (1.635, 23.91)),
    (2.383, 0.232, None),  # 5
    (3.6079, 0.268, (1.535, 56.16)),
    (3.4, 0.333, None),
    (-2.6281, 0.488, (1.544, 55.57)),
    (-0.6567, 0.069, None),
    (2.423, 0.223, (1.535, 56.16)),  # 10
    (0.736, 0.383, None),
    (-2.5616, 0.195, (1.535, 56.16)),
    (-80.3679, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.542, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.5529, -4.475e-02, 2.53e-02, -5.731e-01, 7.221e-01, 9.255e-01, -2.96e+00),
    3: (0.0, -3.264e-01, 2.073e+00, -7.936e+00, 1.776e+01, -2.56e+01, 1.558e+01),
    4: (0.0, -5.312e-01, 3.695e+00, -1.211e+01, 2.411e+01, -3.265e+01, 2.091e+01),
    5: (-26.44, -1.288e-01, 1.594e+00, -3.988e+00, 5.913e+00, -6.945e+00, 4.41e+00),
    6: (0.0, -4.876e-01, 4.384e-01, -4.459e-01, 1.118e+00, -8.321e-01, 0.0),
    7: (0.0, -2.565e-01, 1.183e-01, -2.816e-01, 4.144e-01, 0.0, 0.0),
    8: (0.0, 1.65e-01, -6.893e-02, -4.22e-03, -8.912e-02, 5.659e-02, 0.0),
    9: (-4.677, -2.263e-01, 3.482e-01, -1.691e-01, 9.138e-02, -6.628e-02, 1.613e-02),
    10: (0.0, -3.285e-01, 7.124e-02, 1.991e-02, -1.178e-02, 3.772e-03, -1.021e-03),
    11: (-8.073, -2.039e-01, 9.629e-02, -4.098e-02, 1.397e-02, -3.311e-03, 3.329e-04),
    12: (0.0, 5.874e-02, -8.311e-03, 1.666e-04, 1.675e-04, 0.0, 0.0),
    13: (0.0, -3.244e-02, 6.388e-03, -1.115e-03, 7.448e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9354427B2/example-6")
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

"""US7755854B2/example-11: miniature camera lens, 4 elements, 3.99 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.99 / 2.88
HALF_FIELD = 29.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (4.437, 0.91, (1.5318, 56)),
    (-1.692, 0.1, None),
    (3.332, 0.4, (1.607, 27)),
    (1.402, 0.76, None),  # 5
    (-1.893, 0.78, (1.5318, 56)),
    (-0.824, 0.23, None),
    (-9.459, 0.5, (1.5318, 56)),
    (1.002, 0.4, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (3.06963, -9.09842e-02, -4.26341e-02, -2.68432e-02, 0.0, 0.0),
    3: (0.295776, -3.40268e-03, 1.56994e-02, -2.96831e-02, 0.0, 0.0),
    4: (1.69798, -5.15699e-02, 1.03182e-01, -3.84753e-02, 0.0, 0.0),
    5: (-1.0431, -4.20513e-02, 6.30603e-02, 4.04641e-02, -3.51919e-02, 0.0),
    6: (-6.65112, -3.67947e-03, 1.85963e-02, 1.83005e-02, -6.7512e-03, 0.0),
    7: (-3.43373, -5.05171e-02, 6.73357e-02, -1.29721e-02, 2.40539e-03, -6.08799e-04),
    8: (28.5728, -3.92915e-02, 1.43897e-02, 4.16282e-03, -5.21667e-03, 1.1766e-03),
    9: (-9.7156, -9.80937e-02, 4.07515e-02, -1.18892e-02, 1.57302e-03, -8.8919e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7755854B2/example-11")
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

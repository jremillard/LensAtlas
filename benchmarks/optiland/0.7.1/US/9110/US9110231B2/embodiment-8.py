"""US9110231B2/embodiment-8: camera lens, 9 elements, 1 mm, f/2.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 2.71
HALF_FIELD = 43.724

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0009, 0.0515, (1.525, 70.3)),  # 1
    (0.4142, 0.23, None),
    (-1.363, 0.0344, (1.69895, 30)),
    (-3.9579, 0.0043, None),
    (0.9411, 0.088, (1.8042, 46.5)),  # 5
    (-2.6809, 0.0644, None),
    (INF, 0.1074, None),  # 7: stop
    (-2.0351, 0.0429, (1.68893, 31.1)),
    (0.3827, 0.2197, (1.91082, 35.2)),
    (-1.2206, 0.1797, None),  # 10
    (-0.7253, 0.0472, (2.00178, 19.3)),
    (-11.0321, 0.0043, None),
    (19.1133, 0.0833, (1.8042, 46.5)),
    (-1.9278, 0.1523, None),
    (10.0227, 0.2461, (2.001, 29.1)),  # 15
    (-1.1065, 0.0889, None),
    (-1.0925, 0.0515, (1.69895, 30)),
    (-7.0575, 0.492025, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 5.45151e-02, 2.45062e+01, -4.60967e+02, 4.77007e+03, -1.48213e+04),
    8: (0.0, 2.73912e-01, 7.42251e+00, -2.3629e+02, 3.56354e+03, -2.46044e+04),
    11: (0.0, -1.99685e+00, 8.49723e+00, -6.37756e+02, 8.78338e+03, -5.93783e+04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110231B2/embodiment-8")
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

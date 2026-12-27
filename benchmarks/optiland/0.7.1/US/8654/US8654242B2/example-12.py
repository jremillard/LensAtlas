"""US8654242B2/example-12: miniature camera lens, 4 elements, 3.962 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.962 / 2.8
HALF_FIELD = 36.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (3.898, 0.773, (1.497, 81.61)),
    (-2.524, 0.636, None),
    (-1.163, 0.3, (1.632, 23.41)),
    (-1.733, 0.516, None),  # 5
    (14.168, 1.081, (1.5447, 56.15)),
    (-2.129, 0.4, None),
    (5.902, 0.45, (1.5447, 56.15)),
    (1.161, 0.594, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.728, -5.8462e-02, -9.8713e-03, -1.426e-01, 2.3855e-01, -2.4086e-01, 8.4941e-02, 0.0),
    3: (3.8463, -5.3699e-02, 2.9418e-02, -7.9605e-02, 1.585e-01, -1.4738e-01, 5.6192e-02, 0.0),
    4: (-3.3413, -1.2915e-01, 3.9888e-01, -3.6717e-01, 2.1473e-01, -7.4718e-02, 1.2071e-02, 0.0),
    5: (-17.023, -3.268e-01, 9.3412e-01, -1.4471e+00, 1.6513e+00, -1.286e+00, 6.2272e-01, -1.6332e-01),
    6: (6.9766, -5.8809e-02, 5.4584e-02, -5.1044e-02, 2.2469e-02, -5.4223e-03, 5.3021e-04, 0.0),
    7: (0.0, 1.0747e-02, -2.0621e-03, -2.8274e-03, 1.2984e-03, -4.6925e-04, 1.0462e-04, 0.0),
    8: (-196.1, -1.8946e-01, 5.1005e-02, -6.6501e-03, -1.5519e-03, 1.0531e-03, -1.6313e-04, 0.0),
    9: (-4.7431, -8.8521e-02, 3.2516e-02, -8.8001e-03, 1.491e-03, -1.4098e-04, 5.4495e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-12")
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

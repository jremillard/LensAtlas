"""US12554178B2/example-4: camera lens, 20 elements, 97.23 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 97.23 / 2.88
HALF_FIELD = 12.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (-87.304, 1.89, (1.90018, 37.5)),  # 1
    (31.676, 14.23, (1.65589, 33.4)),
    (-88.869, 0.1, None),
    (200.218, 4.12, (1.84891, 24)),
    (-176.528, 6.83, None),  # 5
    (60.718, 9.67, (1.49674, 81.7)),
    (-52.644, -0.03, None),
    (-119.201, 1.81, (1.65882, 33.2)),
    (37.467, 3.04, None),
    (102.722, 1.78, (1.84676, 23.8)),  # 10
    (49.442, 5.65, (1.62499, 64.4)),
    (-314.146, 0.2, None),
    (40.889, 6.4, (1.73134, 54.5)),
    (-247.204, 2.82, None),
    (INF, 3.63, None),  # 15: stop
    (-108.719, 0.79, (1.9006, 37.4)),
    (39.919, 3.05, None),
    (-533.007, 1.22, (1.91521, 32.1)),
    (36.279, 5.43, (1.92286, 18.9)),
    (-171.574, 18.25, None),  # 20
    (89.651, 1.69, (1.92292, 19.3)),
    (44.378, 2.87, None),
    (103.849, 4.96, (1.58313, 59.4)),
    (-65.886, 1.49, None),
    (124.749, 5.76, (1.73746, 53.9)),  # 25
    (-51.253, 9.98, None),
    (-377.683, 4.47, (1.90053, 37.4)),
    (51.355, 7.26, (1.60145, 39)),
    (-33.786, 1.61, None),
    (-40.284, 1.19, (1.58313, 59.4)),  # 30
    (33.956, 7.79, None),
    (-26.018, 7.46, (1.81625, 46.6)),
    (-53.874, -0.06, None),
    (62.385, 5.92, (1.4967, 81.9)),
    (-118.74, 6.71, None),  # 35
    (735.319, 1.83, (1.70004, 30.1)),
    (112.303, 14.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 1.42671e-06, 4.18018e-09, 1.15895e-12, 5.19331e-15),
    24: (0.0, 1.75596e-06, 4.29665e-09, -3.88295e-12, 1.80763e-14),
    30: (0.0, -8.56454e-06, 7.60633e-08, -3.68738e-10, 5.42586e-13),
    31: (0.0, -6.48869e-06, 7.22512e-08, -3.07607e-10, 4.08475e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12554178B2/example-4")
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

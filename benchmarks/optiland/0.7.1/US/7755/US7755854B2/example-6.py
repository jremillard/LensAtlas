"""US7755854B2/example-6: miniature camera lens, 4 elements, 5.65 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.65 / 2.88
HALF_FIELD = 31.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (2.032, 1.17, (1.48749, 70.2)),
    (-19.387, 0.07, None),
    (7.124, 0.4, (1.607, 27)),
    (2.859, 0.89, None),  # 5
    (-4.305, 1.34, (1.5318, 56)),
    (-1.347, 0.2, None),
    (-11.786, 0.65, (1.5318, 56)),
    (1.608, 0.8, None),
    (INF, 0.1, (1.51633, 64.1)),  # 10
    (INF, 0.750527, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.67766, 4.6248e-03, 2.462e-03, -4.2156e-03, 0.0, 0.0),
    3: (-30.0, -2.2218e-02, -2.1619e-02, 4.8043e-03, 0.0, 0.0),
    4: (6.2524, -2.018e-02, -3.0889e-02, 1.4047e-02, 0.0, 0.0),
    5: (2.5869, -3.4472e-03, -1.3727e-02, 4.1297e-03, 2.5964e-03, 0.0),
    6: (7.2372, 6.2576e-03, -1.4484e-02, 7.5804e-03, -2.2132e-03, 0.0),
    7: (-4.135, -3.7854e-02, 9.9163e-03, -3.5426e-03, 1.4842e-03, -2.0334e-04),
    8: (17.963, -5.0098e-02, 8.7482e-03, 9.5236e-04, -3.0031e-04, 1.8034e-05),
    9: (-8.6658, -4.3034e-02, 9.5044e-03, -1.5622e-03, 1.3987e-04, -5.0714e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7755854B2/example-6")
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

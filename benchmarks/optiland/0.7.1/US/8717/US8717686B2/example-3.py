"""US8717686B2/example-3: camera lens, 10 elements, 28.7 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 28.7 / 1.85
HALF_FIELD = 37.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.3292, 1.5, (1.72915, 54.66)),  # 1
    (22.8109, 5.5771, None),
    (35.4413, 1.5, (1.5168, 64.11)),
    (23.481, 0.2, (1.5205, 50.97)),
    (21.5311, 17.0, None),  # 5
    (37.4414, 3.3161, (1.816, 46.62)),
    (104.2195, 1.3, (1.51822, 58.94)),
    (40.6864, 10.8827, None),
    (35.8877, 5.2516, (1.69679, 55.52)),
    (-232.6661, 5.9928, None),  # 10
    (INF, 5.0287, None),  # 11: stop
    (31.906, 1.3, (1.75519, 27.51)),
    (27.2893, 5.6256, None),
    (-25.1103, 1.4, (1.78472, 25.68)),
    (30.2467, 5.0249, (1.80332, 41.71)),  # 15
    (-69.5995, 0.1, None),
    (160.9651, 5.4531, (1.8061, 40.94)),
    (-31.3476, 38.900057, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.6948e-06, -3.2588e-08, 6.9827e-11, -2.503e-13),
    16: (0.0, 1.278e-05, 8.5592e-09, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8717686B2/example-3")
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

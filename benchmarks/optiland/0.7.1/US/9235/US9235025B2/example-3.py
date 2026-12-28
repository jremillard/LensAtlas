"""US9235025B2/example-3: camera lens, 10 elements, 55.42 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 55.42 / 1.45
HALF_FIELD = 21.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.053, 5.48, (1.854, 40.4)),  # 1
    (-177.868, 1.44, None),
    (-89.439, 1.3, (1.80809, 22.8)),
    (104.212, 0.74, None),
    (83.91, 5.52, (1.883, 40.8)),  # 5
    (-91.963, 0.48, None),
    (199.53, 3.16, (1.80809, 22.8)),
    (-75.997, 1.6, (1.7725, 49.6)),
    (32.008, 11.19, None),
    (INF, 1.5, None),  # 10: stop
    (262.122, 5.01, (1.804, 46.6)),
    (-26.706, 1.2, (1.69895, 30.1)),
    (64.679, 8.08, None),
    (-15.491, 1.5, (1.85478, 24.8)),
    (-61.957, 6.35, (1.883, 40.8)),  # 15
    (-20.907, 0.15, None),
    (134.693, 5.51, (1.854, 40.4)),
    (-54.17, 40.24, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.13244e-06, -2.33779e-09, 5.23767e-12, -4.15074e-15, 0.0),
    9: (0.0, 2.14399e-06, -1.36148e-08, 1.72068e-10, -7.81277e-13, 1.01527e-15),
    18: (0.0, 1.02853e-06, 1.97165e-09, -4.66405e-12, 4.24595e-15, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9235025B2/example-3")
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

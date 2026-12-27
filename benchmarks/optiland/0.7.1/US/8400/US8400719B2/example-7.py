"""US8400719B2/example-7: camera lens, 8 elements, 17.294 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 17.294 / 1.83
HALF_FIELD = 32.5142

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.6645, 3.4119, (1.883, 40.8)),  # 1
    (95.596, 0.2, (1.56732, 42.8)),
    (95.596, 1.0, (1.51226, 57.6)),
    (8.4264, 4.9987, None),
    (INF, 4.2257, None),  # 5: stop
    (-6.5243, 0.7, (1.84065, 23.9)),
    (-368.5524, 0.01, (1.56732, 42.8)),
    (-368.5524, 2.683, (1.883, 40.8)),
    (-9.8388, 0.2, None),
    (INF, 0.01, None),  # 10
    (96.0534, 2.546, (1.72916, 54.7)),
    (-20.5608, 1.2863, None),
    (-34.1886, 2.8858, (1.72916, 54.7)),
    (-14.9795, 17.354986, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 6.9852e-05, 1.77801e-07, -5.03014e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-7")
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

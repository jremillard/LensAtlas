"""US7777974B2/example-3: camera lens, 11 elements, 62.2 mm, f/2.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 62.2 / 2.94
HALF_FIELD = 19.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.155, 1.2, (1.81554, 44.35)),  # 1
    (21.627, 3.13, None),
    (26.048, 4.97, (1.8044, 39.57)),
    (-92.734, 1.95, None),
    (24.946, 2.82, (1.603, 65.47)),  # 5
    (76.3, 1.29, None),
    (-105.025, 1.2, (1.64769, 33.79)),
    (21.392, 2.96, None),
    (INF, 2.38, None),  # 9: stop
    (-28.665, 1.2, (1.72825, 28.46)),  # 10
    (67.54, 4.74, (1.6779, 50.7)),
    (-26.943, 0.2, None),
    (644.209, 2.6, (1.7859, 44.18)),
    (-40.34, 1.1, None),
    (-136.79, 2.62, (1.7552, 27.51)),  # 15
    (-36.281, 1.2, (1.651, 56.17)),
    (29.881, 11.92, None),
    (49.534, 8.38, (1.63854, 55.48)),
    (-40.027, 1.2, (1.75692, 31.59)),
    (-133.204, 38.487937, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0423, -2.0662e-06, -1.8298e-08, 1.1e-10, -2.6219e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7777974B2/example-3")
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

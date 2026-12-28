"""US9829681B2/embodiment-2: camera lens, 13 elements, 46.39 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 46.39 / 3.5
HALF_FIELD = 16.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.507, 2.92, (1.6968, 55.5)),  # 1
    (-75.65, 0.15, None),
    (21.575, 3.84, (1.6968, 55.5)),
    (-35.587, 1.3, (1.84666, 23.8)),
    (70.999, 0.93, None),  # 5
    (96.332, 1.0, (1.91082, 35.3)),
    (14.817, 2.09, None),
    (-16.805, 1.1, (1.8061, 40.9)),
    (17.099, 2.51, (1.84666, 23.8)),
    (-31.752, 8.47, None),  # 10
    (INF, 1.38, None),  # 11: stop
    (-90.127, 1.81, (1.6968, 55.5)),
    (-23.402, 0.2, None),
    (33.635, 2.89, (1.6968, 55.5)),
    (-17.086, 1.2, (1.76192, 26.5)),  # 15
    (-56.766, 1.24, None),
    (-43.867, 1.47, (1.84666, 23.8)),
    (-21.654, 1.0, (1.6968, 55.5)),
    (46.687, 13.43, None),
    (39.884, 5.75, (1.58313, 59.4)),  # 20
    (-23.659, 3.35, None),
    (-14.126, 1.24, (1.84666, 23.8)),
    (-42.348, 16.08, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 2.69015e-05, 1.37498e-07, -7.75918e-10, 6.57048e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9829681B2/embodiment-2")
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

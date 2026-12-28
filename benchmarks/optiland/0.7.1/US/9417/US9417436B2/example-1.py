"""US9417436B2/example-1: camera lens, 13 elements, 35.47 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 35.47 / 1.45
HALF_FIELD = 31.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.581, 3.67, (1.58313, 59.4)),  # 1
    (25.696, 13.7, None),
    (-102.612, 1.93, (1.48749, 70.2)),
    (46.007, 2.24, None),
    (72.682, 7.07, (1.91082, 35.3)),  # 5
    (-93.316, 3.65, None),
    (-47.186, 1.84, (1.6727, 32.1)),
    (92.285, 3.38, None),
    (95.078, 4.11, (1.755, 52.3)),
    (-703.628, 0.2, None),  # 10
    (79.989, 8.34, (1.497, 81.5)),
    (-51.26, 7.78, None),
    (46.086, 5.51, (1.91082, 35.3)),
    (3926.015, 1.51, None),
    (174.984, 4.9, (1.497, 81.5)),  # 15
    (-60.342, 1.56, (1.65412, 39.7)),
    (30.716, 5.98, None),
    (INF, 6.96, None),  # 18: stop
    (-23.207, 1.86, (1.7552, 27.5)),
    (687.472, 3.48, (1.59522, 67.7)),  # 20
    (-75.684, 0.28, None),
    (83.032, 7.12, (1.59522, 67.7)),
    (-36.627, 0.52, None),
    (-165.342, 4.42, (1.854, 40.4)),
    (-43.794, 39.360242, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.23353e-06, -5.77048e-09, 1.2027e-11, -2.89347e-14, 1.81064e-17),
    24: (0.0, -6.59372e-06, -5.86159e-10, -3.77096e-12, -2.14714e-15, 6.22348e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9417436B2/example-1")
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

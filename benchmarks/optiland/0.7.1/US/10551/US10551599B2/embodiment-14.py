"""US10551599B2/embodiment-14: camera lens, 12 elements, 33.13 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 33.13 / 1.4
HALF_FIELD = 33.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (320.116, 2.8, (1.51633, 64.1)),  # 1
    (41.977, 5.78, None),
    (174.176, 2.3, (1.51823, 58.9)),
    (39.095, 14.53, None),
    (83.274, 4.44, (1.7725, 49.6)),  # 5
    (-395.333, 6.26, None),
    (57.067, 5.14, (1.7725, 49.6)),
    (-200.681, 8.71, None),
    (607.365, 6.47, (1.7725, 49.6)),
    (-28.883, 1.5, (1.65412, 39.7)),  # 10
    (57.419, 4.23, None),
    (INF, 7.82, None),  # 12: stop
    (-19.812, 1.6, (1.80518, 25.4)),
    (162.417, 4.9, (1.83481, 42.7)),
    (-75.797, 0.2, None),  # 15
    (-470.465, 6.6, (1.7725, 49.6)),
    (-32.806, 0.2, None),
    (-154.187, 6.32, (1.7725, 49.6)),
    (-34.95, 1.0, None),
    (-506.331, 3.0, (1.755, 52.3)),  # 20
    (-258.257, 1.07, None),
    (129.636, 5.93, (2.0033, 28.3)),
    (108.301, 30.7, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (4.82454, 1.27386e-05, 2.4658e-09, -1.63965e-11, 1.16481e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10551599B2/embodiment-14")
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

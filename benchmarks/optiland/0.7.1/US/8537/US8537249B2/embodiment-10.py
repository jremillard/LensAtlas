"""US8537249B2/embodiment-10: camera lens, 14 elements, 46.351 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 46.351 / 4.12
HALF_FIELD = 13.3999

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.5509, 3.9755, (1.48749, 70.4)),  # 1
    (-519.191, 0.15, None),
    (51.782, 1.0, (1.85026, 32.3)),
    (34.9599, 5.0, (1.497, 81.6)),
    (174.2956, 1.0928, None),  # 5
    (816.5766, 0.8, (1.8061, 33.3)),
    (12.3706, 2.0468, (1.94595, 18)),
    (23.6755, 1.3728, None),
    (-29.7128, 0.7, (1.8042, 46.5)),
    (963.8127, 12.7265, None),  # 10
    (17.0583, 3.8949, (1.73077, 40.5)),
    (250.1186, 1.5545, None),
    (INF, 1.5, None),  # 13: stop
    (32.085, 0.8, (1.90366, 31.3)),
    (11.5461, 3.9564, (1.48749, 70.4)),  # 15
    (50.387, 1.6, None),
    (20.6014, 5.0, (1.58913, 61.3)),
    (-19.6206, 0.7, (1.76182, 26.6)),
    (-30.1835, 4.447, None),
    (34.7886, 0.7, (1.7725, 49.6)),  # 20
    (15.5636, 18.1701, None),
    (-19.9073, 0.8, (1.8042, 46.5)),
    (549.0279, 2.275, None),
    (48.0291, 3.6863, (1.84666, 23.8)),
    (-65.0183, 15.051278, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.49807e-05, -1.54639e-08, -2.07445e-09, -1.62546e-11),
    12: (0.0, -4.11674e-06, 1.04608e-07, -4.69379e-09, 1.31157e-12),
    17: (0.0, -3.28399e-05, 1.1361e-07, -2.10255e-09, 1.70015e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8537249B2/embodiment-10")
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

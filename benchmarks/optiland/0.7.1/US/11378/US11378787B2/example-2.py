"""US11378787B2/example-2: camera lens, 9 elements, 41.92 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 41.92 / 1.85
HALF_FIELD = 27.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-96.518, 4.0, (1.85896, 22.7)),  # 1
    (115.425, 0.26, None),
    (104.134, 3.35, (1.48749, 70.2)),
    (20.842, 7.1, (1.8061, 40.9)),
    (-51.757, 1.91, None),  # 5
    (INF, 9.47, None),  # 6: stop
    (-31.785, 2.96, (1.53775, 74.7)),
    (-13.58, 2.96, (1.69895, 30.1)),
    (139.915, 2.0, None),
    (-135.726, 1.79, (1.883, 40.8)),  # 10
    (-37.333, 0.36, None),
    (-399.907, 2.33, (1.883, 40.8)),
    (-39.544, 0.87, None),
    (-659.641, 3.12, (2.0033, 28.3)),
    (-89.073, 12.05, None),  # 15
    (-35.181, 3.0, (1.71736, 29.5)),
    (-579.717, 13.97, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 1.11348e-05, -6.54297e-09, 1.45473e-10, -3.78548e-13, 6.79599e-16),
    16: (0.0, -4.25646e-06, 7.76315e-08, -4.15916e-10, 1.07574e-12, -1.00091e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11378787B2/example-2")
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

"""US8107175B2/example-5: camera lens, 5 elements, 18.706 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 18.706 / 2.82
HALF_FIELD = 38.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.7878, 1.5, (1.59201, 67.02)),  # 1
    (8.4332, 14.4, None),
    (16.3282, 3.5, (1.7725, 49.61)),
    (-183.2536, 4.0, None),
    (INF, 2.7, None),  # 5: stop
    (-53.2817, 1.0, (1.69895, 30.13)),
    (11.2489, 3.5, (1.58913, 61.25)),
    (-20.4074, 7.05068, None),
    (81.0967, 1.93, (1.6968, 55.53)),
    (884.9269, 18.57967, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.7965, 3.0521e-04, -1.6028e-08, 2.1372e-09, 6.3446e-11),
    8: (0.0, 1.0364e-04, 1.3331e-07, 1.325e-08, 6.1729e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8107175B2/example-5")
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

"""US8107175B2/example-9: camera lens, 5 elements, 18.71 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 18.71 / 2.82
HALF_FIELD = 38.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.2621, 1.62, (1.58313, 59.46)),  # 1
    (8.9855, 13.98, None),
    (16.8513, 3.15, (1.804, 46.58)),
    (-191.2235, 4.0499, None),
    (INF, 2.8, None),  # 5: stop
    (-42.0481, 1.1, (1.6727, 32.11)),
    (9.937, 4.2, (1.59201, 67.02)),
    (-20.6093, 7.16137, None),
    (90.0, 1.88, (1.741, 52.67)),
    (-344.6378, 17.362451, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.3465, 1.8835e-04, 2.7229e-07, 1.8553e-09, 3.2823e-11),
    8: (0.0, 8.4311e-05, 1.2541e-06, -4.5796e-08, 9.0906e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8107175B2/example-9")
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

"""US8107175B2/example-2: camera lens, 5 elements, 18.706 mm, f/2.82. Optiland 0.7.1.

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
    (30.94749, 1.6, (1.58913, 61.25)),  # 1
    (8.43321, 14.49, None),
    (14.04993, 3.0, (1.71999, 50.23)),
    (-183.25309, 4.0, None),
    (INF, 2.0, None),  # 5: stop
    (-30.30386, 1.0, (1.6727, 32.11)),
    (10.31474, 3.4, (1.58913, 61.25)),
    (-20.40742, 6.74, None),
    (85.3, 1.8, (1.6968, 55.53)),
    (-234.76968, 19.098917, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.3582, 2.1401e-04, 7.7836e-07, -3.7407e-09, 9.2275e-11),
    8: (0.0, 1.3262e-04, 3.0531e-07, 1.9406e-08, 1.3812e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8107175B2/example-2")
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

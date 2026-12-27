"""US8400719B2/example-4: camera lens, 9 elements, 19.999 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 19.999 / 1.76
HALF_FIELD = 28.8697

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.9051, 3.0221, (1.89635, 34.1)),  # 1
    (-67.5303, 0.6223, None),
    (-31.7505, 1.0, (1.57678, 41.1)),
    (28.626, 3.0945, None),
    (INF, 3.6491, None),  # 5: stop
    (-8.3175, 0.7, (1.75447, 26.7)),
    (17.5463, 0.01, (1.56732, 42.8)),
    (17.5463, 2.4762, (1.883, 40.8)),
    (-28.6211, 0.2, None),
    (20.6426, 3.7947, (1.883, 40.8)),  # 10
    (-16.5953, 0.01, (1.56732, 42.8)),
    (-16.5953, 0.7, (1.62169, 35.3)),
    (16.6287, 0.9646, None),
    (21.4792, 2.999, (1.883, 40.8)),
    (-36.4117, 16.76415, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -8.40576e-05, -1.19409e-06, 0.0),
    14: (0.0, 5.76001e-06, 2.37507e-07, 3.2813e-09),
    15: (-1.0, 1.10937e-04, 3.0943e-07, 6.968e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-4")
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

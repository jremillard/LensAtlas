"""US7649699B2/embodiment-5: wide-angle lens, 18 elements, 14.35 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 14.35 / 2.89
HALF_FIELD = 56.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.598, 3.0, (1.78, 50)),  # 1
    (31.238, 12.29, None),
    (63.674, 7.47, (1.6406, 58.4)),
    (68.032, 0.8, (1.7127, 13.8)),
    (79.476, 0.05, (1.6959, 17.7)),  # 5
    (68.33, 0.15, None),
    (39.761, 1.8, (1.78, 50)),
    (16.943, 7.75, None),
    (70.105, 1.8, (1.78, 50)),
    (18.934, 9.57, None),  # 10
    (43.123, 2.0, (1.8294, 45)),
    (15.497, 7.0, (1.7549, 26)),
    (-225.113, 2.65, None),
    (105.224, 9.81, (1.4892, 70.2)),
    (-13.547, 1.2, (1.85, 23)),  # 15
    (-17.952, 4.55, None),
    (-21.783, 1.2, (1.885, 41)),
    (-44.163, 1.0, None),
    (INF, 1.0, None),  # 19: stop
    (25.752, 8.64, (1.6062, 40.5)),  # 20
    (423.392, 1.26, (1.923, 20.8)),
    (34.571, 0.98, None),
    (-354.07, 1.2, (1.8821, 38.6)),
    (20.618, 0.64, (1.6355, 22.7)),
    (33.76, 0.05, (1.5425, 29)),  # 25
    (27.565, 3.81, (1.487, 70.4)),
    (-23.397, 0.2, None),
    (53.779, 4.67, (1.6532, 57.4)),
    (-33.909, 38.48, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.9984e-06, 1.1075e-09, -4.1259e-12, 8.5543e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7649699B2/embodiment-5")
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

"""US10042144B2/embodiment-6: wide-angle lens, 9 elements, 10.3 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.3 / 2.88
HALF_FIELD = 64.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (79.416, 2.35, (1.58313, 59.4)),  # 1
    (14.047, 12.56, None),
    (67.65, 2.35, (1.59522, 67.7)),
    (14.208, 8.09, None),
    (18.52, 5.05, (2.00069, 25.5)),  # 5
    (28.878, 10.48, None),
    (15.666, 4.2, (1.73077, 40.5)),
    (-184.044, 1.25, (1.92286, 18.9)),
    (23.221, 2.0, None),
    (-213.499, 2.5, (1.48749, 70.2)),  # 10
    (-24.009, 1.65, None),
    (INF, 0.55, None),  # 12: stop
    (22.907, 1.65, (1.55332, 71.7)),
    (-79.667, 8.89, None),
    (-57.566, 1.95, (1.497, 81.5)),  # 15
    (-23.283, 1.34, None),
    (-46.878, 1.65, (1.73077, 40.5)),
    (-132.459, 7.57, None),
    (INF, 1.2, (1.51633, 64.1)),
    (INF, 0.5, None),  # 20
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.05763, 1.96033e-05, -3.54949e-08, 1.76153e-10, -2.66654e-13),
    7: (0.0, -4.77795e-05, -4.38578e-08, -7.30949e-09, 7.79123e-11),
    14: (0.0, 2.78219e-06, -1.68836e-07, 0.0, 0.0),
    17: (5.18925, -1.16909e-04, -3.75379e-07, 2.4255e-09, -3.45395e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10042144B2/embodiment-6")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US11927723B2/example-5: wide-angle lens, 8 elements, 10.259 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10.259 / 2.06
HALF_FIELD = 68.572

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.908, 3.2, (1.5316, 55.8)),  # 1
    (29.617, 2.56, None),
    (-96.09, 7.0, (1.91082, 35.3)),
    (9.308, 5.32, None),
    (-10.762, 2.5, (1.95906, 17.5)),  # 5
    (-9.795, 9.08, None),
    (INF, 5.2, None),  # 7: stop
    (9.205, 3.22, (1.497, 81.5)),
    (-21.833, 1.95, None),
    (591.493, 3.02, (1.497, 81.5)),  # 10
    (-6.666, 1.0, (2.001, 29.1)),
    (-19.583, 4.69, None),
    (58.15, 3.85, (1.5316, 55.8)),
    (-7.163, 1.14, None),
    (-9.145, 2.04, (1.5316, 55.8)),  # 15
    (113.38, 2.37, None),
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.99983e-05, 1.03483e-07, -1.26594e-08, 3.49551e-11),
    13: (0.0, -1.33407e-03, -2.82553e-05, 0.0, 0.0),
    15: (0.0, 1.61637e-03, -1.05133e-05, 0.0, 0.0),
    16: (0.0, -1.49039e-03, 1.5462e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11927723B2/example-5")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

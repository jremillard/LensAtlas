"""US9110231B2/embodiment-2: camera lens, 9 elements, 1 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 2.08
HALF_FIELD = 43.712

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.8829, 0.0601, (1.48749, 70.4)),  # 1
    (0.5475, 0.4304, None),
    (-3.7039, 0.0515, (1.658, 36.9)),
    (1.9609, 0.0384, None),
    (1.2257, 0.1432, (2.001, 29.1)),  # 5
    (-3.9627, 0.0793, None),
    (-1.6672, 0.0515, (1.72825, 28.3)),
    (0.6622, 0.2377, (1.8042, 46.5)),
    (-1.1806, 0.0644, None),
    (INF, 0.3081, None),  # 10: stop
    (-0.9781, 0.0473, (1.88661, 35)),
    (-8.7333, 0.0563, None),
    (-1.6107, 0.1066, (1.8042, 46.5)),
    (-0.7618, 0.0043, None),
    (-4.4853, 0.2577, (1.72916, 54.7)),  # 15
    (-0.6764, 0.0644, None),
    (-1.948, 0.0515, (1.75211, 25)),
    (7.9207, 1.037749, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.45288e-01, -2.74546e-02, -2.30199e+00, 6.56186e+00, -2.75505e+01),
    11: (0.0, -1.45027e+00, 1.6949e-01, -5.62269e+01, 3.35282e+02, -1.59966e+03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110231B2/embodiment-2")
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

"""US10012822B2/example-1: camera lens, 12 elements, 12.227 mm, f/3.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 12.227 / 3.62
HALF_FIELD = 41.6844

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.9716, 1.25, (1.8061, 33.3)),  # 1
    (26.9574, 8.3922, (1.5168, 64.2)),
    (290.2979, 0.5, None),
    (66.334, 1.1, (1.90366, 31.3)),
    (11.9766, 5.1398, None),  # 5
    (-74.9292, 0.8, (1.72916, 54.7)),
    (23.7598, 2.2188, None),
    (23.107, 2.2104, (1.94595, 18)),
    (86.8852, 25.4195, None),
    (INF, 1.0, None),  # 10: stop
    (24.2091, 1.5639, (1.58699, 59.5)),
    (-108.2962, 5.968, None),
    (22.0463, 2.0594, (1.5338, 55.6)),
    (-47.0437, 1.0, None),
    (1783.1386, 0.6, (1.8061, 33.3)),  # 15
    (9.6377, 3.5605, (1.59282, 68.6)),
    (-18.963, 3.4558, None),
    (-184.7927, 0.6, (1.59282, 68.6)),
    (14.4229, 5.6361, None),
    (-29.3718, 1.5, (1.5338, 55.6)),  # 20
    (-26.2789, 0.25, None),
    (274.9844, 2.2653, (1.5811, 61.8)),
    (-59.2763, 13.246451, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -2.79478e-05, -7.73874e-07, 3.47864e-08, -8.32552e-10, 7.96233e-12),
    13: (0.0, -3.73188e-05, 2.62144e-06, -1.76305e-07, 4.59616e-09, -8.03868e-11),
    14: (0.0, 2.20394e-05, 7.52495e-07, -7.07784e-08, 9.81716e-10, -3.392e-11),
    20: (0.0, -4.40472e-05, 7.16309e-07, -5.51273e-09, 0.0, 0.0),
    21: (0.0, -4.42085e-05, 5.26469e-07, -3.83691e-09, -3.92159e-12, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10012822B2/example-1")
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

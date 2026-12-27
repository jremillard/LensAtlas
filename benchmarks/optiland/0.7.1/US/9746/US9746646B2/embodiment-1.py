"""US9746646B2/embodiment-1: 6-element f/2.05 miniature camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

L1 = L4 = (1.5441, 56.12)
L2 = (1.6448, 22.44)
L3 = (1.6397, 23.53)
L5 = L6 = (1.5352, 56.12)

ROWS = [  # radius, thickness, glass, K, A4 to A16
    (INF, -0.31, None),  # stop
    (1.53995, 0.586, L1, -0.33341, 1.3666e-03, 2.9702e-02, -2.1774e-02, -9.3438e-03, 1.52e-02, 1.3663e-02, -2.5549e-02),
    (22.07678, 0.058, None, 0, -2.576e-02, 1.4567e-02, 3.6346e-02, -3.8835e-02, -5.7498e-02, 2.441e-03, 3.58e-02),
    (37.19457, 0.243, L2, -1353.7, -9.8237e-03, 3.2261e-02, 2.2134e-02, 6.4311e-04, -4.2221e-02, -7.0047e-02, 9.4446e-02),
    (3.3846, 0.373, None, -2.9129, 2.441e-02, 8.8216e-03, 9.4199e-02, 3.1828e-02, -1.0801e-01, -1.3076e-01, 1.9366e-01),
    (-58.09431, 0.238, L3, -441.28, -2.3399e-02, -6.2691e-02, -2.9843e-02, 3.2513e-02, 4.9103e-02, 2.2515e-02, -5.1583e-02),
    (-92.35499, 0.08, None, 4841.7, -2.6769e-02, -7.133e-02, 5.2181e-03, 3.6132e-02, 2.1292e-02, -2.2877e-04, -1.1071e-02),
    (4.91476, 0.366, L4, 0, -1.3306e-01, 1.0505e-02, 1.0562e-02, 5.7542e-03, 2.2628e-03, -4.7011e-04, -1.2293e-03),
    (5.21559, 0.366, None, 0, -1.0952e-01, 1.2147e-02, 4.905e-03, -1.6616e-03, -8.6107e-04, 7.5762e-05, 1.4271e-04),
    (-7.46637, 0.519, L5, 7.3469, -1.8669e-02, -1.2579e-02, 2.0484e-03, -1.7373e-03, 9.7874e-05, 1.9435e-04, 1.2021e-05),
    (-1.31277, 0.51, None, -3.7865, -3.5819e-02, 1.7662e-02, -1.1281e-03, -6.2566e-05, -7.5645e-05, -4.2074e-06, 2.8034e-06),
    (-2.88094, 0.418, L6, 0, -2.2345e-05, 4.0238e-03, 5.8035e-05, -2.8897e-05, -2.016e-06, 5.95e-08, 4.9453e-08),
    (2.42017, 0.52, None, -19.599, -2.7118e-02, 4.0662e-03, -7.5953e-04, 3.2209e-05, 1.5758e-06, 6.4623e-08, 2.7787e-09),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.189, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, angles):
    lens = Optic("US9746646B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {"surface_type": "even_asphere", "conic": conic, "coefficients": [0.0, *terms]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS, 1, 3.874 / 2.05, (0, 41.4))
lens.ray_tracer.set_aiming("robust")
out = {"f": value(lens.paraxial.f2())}
for number in range(1, 7):
    first = 2 * number - 1  # position in ROWS
    element = build(ROWS[first : first + 2], 1, 0.1, (0,))
    out[f"f_element{number}"] = value(element.paraxial.f2())
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))

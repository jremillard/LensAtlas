"""US10809499B2/example-7: 8-element f/1.2 camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

L1 = L6 = (1.5443, 55.86)
L2 = L4 = L5 = L8 = (1.5348, 55.66)
L3 = L7 = (1.6503, 21.54)

ROWS = [  # radius, thickness, glass, K, A4 to A16
    (10.402, 1.5, L1, -0.2764, -4.787e-04, -6.87e-05, 5.218e-06, -1.856e-07, 1.11e-09, 0, 0),
    (-20.361, 0.005, None, -9.059, 4.425e-05, 5.482e-05, -3.296e-06, 3.192e-08, -1.753e-11, 0, 0),
    (INF, 0.03, None),  # stop
    (55.788, 1.0, L2, 52.06, 1.101e-03, -2.443e-05, 3.312e-06, -3.036e-07, 5.05e-09, 0, 0),
    (-580.859, 0.028, None, 0, -1.12e-04, -3.613e-06, -4.778e-06, 1.336e-07, -3.009e-10, 0, 0),
    (6.296, 0.695, L3, 0, -8.629e-03, 7.967e-04, -5.73e-05, 1.704e-06, -9.932e-09, 0, 0),
    (4.057, 1.303, None, 0, -1.105e-02, 8.693e-04, -7.483e-05, 3.067e-06, -7.107e-08, -1.132e-10, 0),
    (50.551, 1.425, L4, 0, 5.15e-04, -2.429e-04, 1.449e-05, -7.901e-07, -2.307e-09, 0, 0),
    (-94.325, 0.217, None, 0, -1.316e-03, -1.685e-04, -1.08e-06, 3.381e-07, -1.198e-08, 0, 0),
    (9.374, 1.016, L5, 0, -5.112e-03, -2.888e-05, -3.473e-06, 2.746e-07, 0, 0, 0),
    (9.164, 1.085, None, 0, -4.196e-03, -4.279e-05, -6.38e-07, 0, 0, 0, 0),
    (57.036, 1.611, L6, 0, -7.192e-04, 1.68e-04, -2.502e-05, 6.781e-07, 0, 0, 0),
    (-5.241, 0.03, None, -2.951, -4.503e-05, 8.623e-05, -1.371e-05, 3.956e-07, 4.65e-09, 0, 0),
    (17.166, 1.571, L7, 0, -1.324e-03, -3.618e-05, -2.444e-05, 2.934e-06, -1.303e-07, 2.047e-09, 0),
    (7.582, 1.191, None, 0, -1.769e-03, -2.721e-04, 2.353e-05, -1.042e-06, 2.771e-08, -4.203e-10, 2.781e-12),
    (12.898, 1.041, L8, 0, -8.461e-03, 1.614e-04, 9.954e-06, -4.939e-07, 8.192e-09, -4.839e-11, 0),
    (4.278, 0.62, None, -4.467, -5.138e-03, 2.141e-04, -6.403e-06, 1.343e-07, -1.604e-09, 7.75e-12, 0),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.608, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, angles):
    lens = Optic("US10809499B2/example-7")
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


lens = build(ROWS, 3, 10.11 / 1.2, (0, 34.0))
lens.ray_tracer.set_aiming("robust")
out = {"f": value(lens.paraxial.f2())}
for number, first in {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}.items():  # front surface of the element
    element = build(ROWS[first - 1 : first + 1], 1, 0.1, (0,))
    out[f"f_element{number}"] = value(element.paraxial.f2())
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))

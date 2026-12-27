"""US11378781B2/embodiment-2: six-element miniature camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 38.0585
EPD = 5.75 / 1.78

L1 = L5 = (1.5439, 55.95)
L2 = (1.6713, 19.24)
L3 = (1.5835, 28.0)
L4 = (1.615, 25.92)
L6 = (1.5352, 56.12)

ROWS = [  # radius, thickness, glass, k, A4 to A20
    (INF, -0.6, None),
    (2.137, 0.93, L1, 0.026021, 2.9107e-04, 1.428e-03, -1.9057e-03, 1.9303e-03, -1.1475e-03, 3.6415e-04, -5.3279e-05, 0, 0),
    (11.984, 0.121, None, 17.994, -2.7383e-02, 2.2984e-02, -1.2122e-02, 3.625e-03, -5.7212e-04, 4.1239e-05, -4.0855e-06, 0, 0),
    (7.765, 0.3, L2, 0.44297, -4.9101e-02, 4.8734e-02, -2.6862e-02, 1.0613e-02, -2.7912e-03, 5.5992e-04, -5.3348e-05, 0, 0),
    (3.543, 0.552, None, 1.5047, -2.683e-02, 2.9481e-02, 2.5839e-03, -2.516e-02, 2.7364e-02, -1.3038e-02, 2.5979e-03, 0, 0),
    (31.078, 0.421, L3, 0, -3.5105e-02, 1.5118e-02, -3.7096e-02, 4.7234e-02, -4.239e-02, 2.4179e-02, -8.0785e-03, 1.2094e-03, 0),
    (21.515, 0.36, None, -52.834, -4.8495e-02, 2.3006e-02, -1.8153e-02, 3.4636e-03, 2.3283e-03, -1.6757e-03, 3.1884e-04, 0, 0),
    (5.222, 0.336, L4, -13.608, -7.9479e-02, 2.2187e-02, -1.9282e-03, -4.078e-03, 2.0926e-03, -4.6908e-04, 4.0271e-05, 0, 0),
    (5.179, 0.56, None, -30.153, -5.4532e-02, -4.4365e-04, 9.5741e-03, -6.3925e-03, 2.1533e-03, -3.5383e-04, 2.2667e-05, 0, 0),
    (16.86, 0.878, L5, 0, 4.8283e-03, -1.4875e-02, 5.8803e-03, -2.0804e-03, 4.8386e-04, -6.1896e-05, 3.9513e-06, -8.6289e-08, -1.017e-09),
    (-2.476, 0.592, None, -6.5314, 1.6667e-02, -1.4202e-02, 6.7479e-03, -2.4259e-03, 5.7889e-04, -8.6159e-05, 7.7649e-06, -3.9526e-07, 8.8913e-09),
    (-5.503, 0.351, L6, -0.42179, -5.7775e-02, 1.7352e-02, -2.8784e-03, 4.6227e-04, -6.7646e-05, 6.9471e-06, -4.3896e-07, 1.5322e-08, -2.2669e-10),
    (2.364, 0.3, None, -10.614, -5.0421e-02, 1.702e-02, -4.2617e-03, 7.4376e-04, -8.9101e-05, 7.0546e-06, -3.4801e-07, 9.6036e-09, -1.1218e-10),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.69, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, angles=(0,)):
    lens = Optic("US11378781B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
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


lens = build(ROWS, 1, EPD, (0, HALF_FIELD))
lens.ray_tracer.set_aiming("robust")
out = {"f": value(lens.paraxial.f2())}
for number in range(1, 7):
    first = 2 * number - 1  # position in ROWS
    element = build(ROWS[first : first + 2], 1, 0.1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))

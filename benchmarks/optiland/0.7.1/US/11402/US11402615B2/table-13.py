"""US11402615B2/table-13: 7-element f/1.43 miniature camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

L1 = (1.5357, 74.64)
L2 = L3 = (1.661, 20.53)
L4 = L6 = (1.5444, 55.82)
L5 = (1.6359, 23.82)
L7 = (1.5346, 55.69)

ROWS = [  # radius, thickness, glass, K, A4 to A16
    (INF, -0.775, None),  # stop
    (2.44, 1.317, L1, -0.12166, -1.7468e-03, 4.6133e-04, -8.2262e-04, 4.1233e-04, -1.6825e-04, 3.2314e-05, -2.856e-06),
    (7.396, 0.155, None, -13.532, -3.1949e-02, 1.6517e-02, -6.0427e-03, 1.4912e-03, -3.5747e-04, 7.6501e-05, -8.1108e-06),
    (4.107, 0.232, L2, 4.2869, -6.5469e-02, 3.153e-02, -8.1666e-03, 2.7126e-03, -1.2276e-03, 3.3338e-04, -2.601e-05),
    (3.669, 0.588, None, 4.4968, -3.9283e-02, 5.6373e-03, 2.3648e-02, -2.8385e-02, 1.7213e-02, -5.5481e-03, 7.4092e-04),
    (17.072, 0.247, L3, 98.74, -4.6203e-02, 2.6369e-02, -5.5753e-02, 5.0782e-02, -2.6504e-02, 7.1624e-03, -7.6719e-04),
    (7.08, 0.076, None, -56.759, -4.1357e-02, 4.6796e-02, -7.3584e-02, 5.2534e-02, -2.1923e-02, 5.1454e-03, -5.0466e-04),
    (14.539, 0.61, L4, -10.756, -4.8999e-02, 4.4997e-02, -4.3423e-02, 1.9435e-02, -4.0586e-03, 3.8202e-04, -8.7561e-06),
    (809.402, 0.24, None, 11.081, -5.5094e-02, 1.766e-02, -1.1446e-02, 3.4436e-03, 1.278e-04, -2.812e-04, 4.4244e-05),
    (3.664, 0.31, L5, -33.868, -2.0114e-02, -4.0177e-03, 1.4366e-02, -1.2162e-02, 4.0941e-03, -6.4159e-04, 3.9345e-05),
    (2.998, 0.26, None, -18.56, -7.6651e-02, 2.6404e-02, 5.8242e-03, -9.31e-03, 3.1305e-03, -4.4316e-04, 2.3175e-05),
    (2.629, 0.566, L6, -8.4236, 2.9149e-03, -5.3734e-02, 3.4449e-02, -1.1808e-02, 2.1328e-03, -1.9149e-04, 6.8384e-06),
    (-22.223, 0.601, None, 40.241, 5.0512e-02, -6.3989e-02, 2.8713e-02, -7.2505e-03, 1.0303e-03, -7.54e-05, 2.2007e-06),
    (-4.148, 0.531, L7, -0.56486, -8.6515e-02, 2.3695e-02, -1.9248e-03, -5.3748e-05, 1.8882e-05, -1.1531e-06, 2.3668e-08),
    (4.011, 0.615, None, -24.052, -5.455e-02, 1.7171e-02, -3.1503e-03, 3.3458e-04, -2.0992e-05, 7.2582e-07, -1.0562e-08),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.119, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, angles):
    lens = Optic("US11402615B2/table-13")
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


lens = build(ROWS, 1, 5.452 / 1.43, (0, 39.445))
lens.ray_tracer.set_aiming("robust")
out = {"f": value(lens.paraxial.f2())}
for number in range(1, 8):
    first = 2 * number - 1  # position in ROWS
    element = build(ROWS[first : first + 2], 1, 0.1, (0,))
    out[f"f_element{number}"] = value(element.paraxial.f2())
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))

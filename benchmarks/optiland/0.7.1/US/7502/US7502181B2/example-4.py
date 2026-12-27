"""US7502181B2/example-4: phone lens with even and odd aspheric terms. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 31.9
EPD = 2.1534

L1 = (1.472819, 76.6)
L2 = L4 = (1.609211, 27.2)
L3 = (1.533308, 55.5)
L5 = (1.511558, 56.0)
FILTER = (1.518249, 64.1)

ROWS = [  # radius, thickness, glass, K, A4, A5, A6, A7, A8, A9, A10
    (3.4295, 1.14508, L1, 2.9127992, -1.8e-02, 1.9e-02, -1.4e-02, -4e-03, -7.6e-04, 8.2e-03, -4.2e-03),
    (-11.9463, 0.0, None, -27.483638, 1.5e-02, -1.3e-02, -1.3e-03, -3.8e-03, 4.5e-04, 1.7e-03, -1.2e-03),
    (INF, 0.20369, None),  # stop
    (9.1598, 0.65001, L2, 28.0378522, 1.2e-02, -2.1e-02, 1.6e-02, -2.3e-02, -1.3e-02, 2.7e-02, -9.4e-03),
    (3.9645, 1.17969, None, 2.1494882, -7.9e-03, 1.7e-02, -1.6e-02, -9.7e-03, 4.6e-03, 5.6e-03, -2.9e-03),
    (-4.5982, 1.29005, L3, 2.5376019, -1.7e-02, 1.5e-02, 1.2e-03, -5.3e-03, -2.5e-04, 3.1e-03, -1e-03),
    (-2.0212, 0.1, None, -0.6787105, -6.8e-03, 1.1e-02, -2.6e-04, -1.5e-03, -4.9e-04, 3.5e-04, 9.6e-05),
    (4.6211, 0.65121, L4, -1.578685, -1.5e-02, 5.3e-03, -2.3e-03, 5.3e-04, -2.3e-04, 1.1e-04, -1.7e-05),
    (2.3984, 0.49999, None, -0.7150138, -4.9e-02, 2e-02, -3e-03, -8e-04, 2.8e-04, 1.7e-05, -1.1e-05),
    (2.1229, 0.75768, L5, -7.2276111, -3e-02, 5.4e-03, 9.1e-04, 1.2e-04, -3.3e-05, -3.4e-05, 6.9e-06),
    (1.6391, 0.76065, None, -4.723685, -3e-02, 7.7e-03, -1.6e-04, -2.4e-04, -5.2e-05, 1.9e-05, 2.2e-06),
    (INF, 0.31043, FILTER),
    (INF, 0.6448, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, angles):
    lens = Optic("US7502181B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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


lens = build(ROWS, 3, EPD, (0, 22.3, HALF_FIELD))
lens.ray_tracer.set_aiming("robust")
focal = value(lens.paraxial.f2())

out = {"f": focal}
for number, first in enumerate((0, 3, 5, 7, 9), start=1):  # position of the front surface in ROWS
    element = build(ROWS[first : first + 2], 1, 0.1, (0,))
    out[f"f_element{number}"] = value(element.paraxial.f2())
angle = 15.95
height = abs(value(lens.trace_generic(0, angle / HALF_FIELD, 0, 0, D).y))
out["dist"] = 100 * (height / (focal * math.tan(math.radians(angle))) - 1)
print(json.dumps(out))

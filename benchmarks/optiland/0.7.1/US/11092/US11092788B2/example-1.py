"""US11092788B2/example-1: eleven-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

ROWS = [  # radius, thickness, (index, Abbe number) or None
    (19.01414, 0.99, (1.95375, 32.32)),
    (13.21044, 2.69, None),
    (18.80483, 1.21, (1.91083, 35.26)),
    (10.76444, 3.19, None),
    (28.4207, 1.6, (1.58135, 59.4)),
    (9.40102, 4.03, None),
    (INF, 3.63, (1.48749, 70.42)),
    (13.75262, 1.41, None),
    (21.79808, 5.33, (1.60342, 38.01)),
    (-113.93623, 0.2, None),
    (28.52005, 6.58, (1.62005, 36.35)),
    (-21.98843, 6.43, None),
    (INF, 4.06, None),
    (-42.07139, 2.97, (1.95375, 32.32)),
    (16.619, 4.31, (1.53775, 74.7)),
    (-16.619, 0.2, None),
    (61.56997, 5.4, (1.53775, 74.7)),
    (-11.589, 1.88, (1.91083, 35.26)),
    (-23.92552, 0.2, None),
    (49.91389, 6.67, (1.48749, 70.42)),
    (-22.23213, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 8.733, None),
]

ASPHERES = {  # K, then A3 to A20
    5: (0,
        -1.2046691e-18, 9.3019521e-04, -2.6660648e-04, 5.926174e-05, -5.6476448e-06,
        -1.2576443e-06, 3.1331558e-07, 9.977385e-09, -8.1092582e-09, 2.7716769e-10,
        1.1227093e-10, -7.6256237e-12, -8.6296256e-13, 7.7451525e-14, 3.4697903e-15,
        -3.6855671e-16, -5.6936564e-18, 6.8283373e-19),
    6: (0,
        2.2888713e-17, 1.1123324e-03, -4.1617168e-04, 8.446589e-05, -2.2416834e-06,
        -2.5102331e-06, 1.6018785e-07, 6.0424532e-08, -5.1746091e-09, -8.3613188e-10,
        7.7626188e-11, 7.1833497e-12, -6.2029402e-13, -4.0573836e-14, 2.5548125e-15,
        1.4947384e-16, -4.2753154e-18, -2.7343114e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11092788B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 13,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=52.6)
    lens.wavelengths.add(D, is_primary=True)
    return lens


EPD = 8.307 / 1.85
lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# Cut after surface 21: the back focus with the plate as air.
y, u = build(ROWS[:21], EPD).paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))

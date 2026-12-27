"""US12754396B2/example-1: sixteen-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 49.063
EPD = 24.25 / 2.58

ROWS = [  # radius, thickness, glass, K, A4 to A12
    (41.9834, 3.8369, (1.717, 47.9)),
    (16.1337, 5.2136, None),
    (25.1324, 1.5754, (1.4971, 81.6), 0, 5.79806e-05, -4.42528e-07, 1.66842e-09, -3.20578e-12, 0),
    (15.6138, 9.6047, None, 0, 4.55357e-05, -5.70145e-07, 1.02342e-09, 4.49052e-13, -2.1488e-14),
    (7761.9528, 3.5285, (1.497, 81.6)),
    (25.9284, 0.01, (1.56732, 42.8)),
    (25.9284, 9, (1.85026, 32.3)),
    (-539.9251, 2.1106, None),
    (-38.0451, 2.7531, (1.92119, 24)),
    (63.7007, 0.3146, None),
    (31.3407, 9, (1.81055, 41.1), 0, 1.88145e-05, 5.12576e-08, -5.68953e-11, -2.03347e-12, 7.15591e-15),
    (-104.9246, 1.4983, None, 0, 4.53099e-05, 1.00345e-07, 7.86047e-10, -5.743e-12, 1.08705e-14),
    (INF, 1, None),
    (45.0974, 1.5, (1.801, 35)),
    (25.767, 0.01, (1.56732, 42.8)),
    (25.767, 6.8029, (1.55032, 75.5)),
    (-21.2814, 2.2316, None),
    (65.4234, 3.6545, (1.98612, 16.5)),
    (-1297.0611, 0.9152, None),
    (-192.0101, 1.5933, (1.68948, 31), 0, -1.04448e-05, 1.57072e-07, -1.11369e-09, 3.02164e-12, 0),
    (26.0668, 8.9401, None, 0, -8.69629e-06, 1.42837e-07, -9.90342e-10, 2.50361e-12, 0),
    (128.1058, 7.5865, (1.497, 81.6)),
    (-26.6454, 3.1613, None),
    (-42.9771, 2.9819, (1.77047, 29.7)),
    (40.8883, 0.01, (1.56732, 42.8)),
    (40.8883, 7.9738, (1.55332, 71.7)),
    (-58.3434, 15.8, None, 0, 1.55188e-05, -3.13592e-09, 7.20771e-12, -2.30043e-14, 0),
    (INF, 1.8, (1.5168, 64.2)),
    (INF, 1.5, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12754396B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    extra = {}
    if shape:
        conic, *terms = shape
        extra = {"surface_type": "even_asphere", "conic": conic,
                 "coefficients": [0.0, *terms]}  # starts with r^2
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 13,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air", **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

# From surface 27: the two thicknesses up to surface 29, then the focus behind surface 29.
y, u = lens.paraxial.marginal_ray()
out = {
    "f": value(lens.paraxial.f2()),
    "bf": 15.8 + 1.8 - value(y[-2]) / value(u[-2]),
    "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y)),
}
print(json.dumps(out))

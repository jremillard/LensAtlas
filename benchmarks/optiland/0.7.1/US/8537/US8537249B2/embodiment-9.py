"""US8537249B2/embodiment-9: fourteen-element camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 13.4054
EPD = 46.351 / 4.12

ROWS = [  # radius, thickness, glass, K, A4 to A10
    (79.7582, 4.0102, (1.48749, 70.4)),
    (-356.4749, 0.15, None),
    (51.686, 1, (1.85026, 32.3)),
    (35.0641, 5, (1.497, 81.6)),
    (164.3304, 1.1384, None),
    (-1539.9253, 0.8, (1.8061, 33.3)),
    (12.4226, 2.104, (1.94595, 18)),
    (24.2351, 1.4039, None),
    (-29.7929, 0.7, (1.8042, 46.5)),
    (5547.2637, 12.9709, None),
    (16.9718, 3.9388, (1.73077, 40.5), 0, -2.43371e-05, -5.28356e-08, -1.80635e-09, -1.88606e-11),
    (200.1884, 1.5716, None, 0, -3.44912e-06, 4.36943e-08, -4.32791e-09, -6.52259e-13),
    (INF, 1.5, None),
    (30.8063, 0.8, (1.90366, 31.3)),
    (11.4236, 3.9466, (1.48749, 70.4)),
    (42.0974, 1.6, None),
    (20.9896, 5, (1.58913, 61.3), 0, -3.15749e-05, 1.11709e-07, -2.33213e-09, 2.11566e-11),
    (-20.1299, 0.7, (1.76182, 26.6)),
    (-30.6907, 3.5497, None),
    (36.9111, 0.7, (1.7725, 49.6)),
    (17.4622, 21.3847, None),
    (-21.1009, 0.8, (1.8042, 46.5)),
    (157.4096, 1.5, None),
    (49.2276, 3.6799, (1.84666, 23.8)),
    (-59.9495, 15.050846, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8537249B2/embodiment-9")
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

y, u = lens.paraxial.marginal_ray()
out = {
    "f": value(lens.paraxial.f2()),
    "bf": -value(y[-2]) / value(u[-2]),
    "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y)),
}
print(json.dumps(out))

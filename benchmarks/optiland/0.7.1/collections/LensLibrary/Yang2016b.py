"""LensLibrary/Yang2016b: fisheye zoom lens at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
POSITIONS = [(3.2, 26.604, 38.0), (3.6, 12.58, 45.602), (4.1, 4.072, 53.762)]  # F-number, d7, d17
A2 = [0.0, -1.74172e-06, 6.94079e-09, -6.54051e-11, 2.04548e-13, -3.48448e-16]  # starts with r^2


def rows(d7, d17):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 17."""
    return [
        (108.248, 2.238, (1.6779, 55.2)),
        (15.908, 22.694, None),  # asphere
        (-41.131, 2.0, (1.618, 63.4)),
        (23.403, 5.818, (1.78472, 25.7)),
        (137.397, 5.921, None),
        (-20.462, 2.685, (1.5168, 64.2)),
        (-25.48, d7, None),
        (29.267, 2.0, (1.50847, 61.2)),
        (631.432, 12.375, None),
        (INF, 0.179, None),  # stop
        (25.937, 5.232, (1.49782, 67.0)),
        (-16.698, 1.0, (1.883, 40.8)),
        (25.856, 7.861, (1.60342, 38.0)),
        (-28.408, 0.0, None),
        (149.053, 1.305, (1.80518, 25.4)),
        (37.205, 3.805, (1.618, 63.4)),
        (-39.784, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(f_number, d7, d17):
    lens = Optic("LensLibrary/Yang2016b")
    lens.surfaces.add(index=0, thickness=INF)
    table = rows(d7, d17)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i == 2:
            extra = {"surface_type": "even_asphere", "conic": -0.245355, "coefficients": A2}
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=i == 10,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air", **extra,
        )  # fmt: skip
    lens.surfaces.add(index=len(table) + 1)
    lens.wavelengths.add(D, is_primary=True)
    lens.set_aperture("EPD", 1.0)
    lens.set_aperture("EPD", abs(value(lens.paraxial.f2())) / f_number)
    return lens


out = {}
for number, (f_number, d7, d17) in enumerate(POSITIONS, start=1):
    lens = build(f_number, d7, d17)
    y, u = lens.paraxial.marginal_ray()
    out[f"f_{number}"] = abs(value(lens.paraxial.f2()))
    out[f"bf_{number}"] = -value(y[-2]) / value(u[-2])
out["zemax_f"] = out["f_1"]
out["zemax_bf"] = out["bf_1"]
print(json.dumps(out))

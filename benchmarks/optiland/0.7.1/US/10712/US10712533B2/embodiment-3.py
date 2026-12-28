"""US10712533B2/embodiment-3: miniature camera lens, 6 elements, 4.209 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.209 / 1.9
HALF_FIELD = 39.845

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.213, None),  # 1: stop
    (2.366, 0.289, (1.6778, 36.45)),
    (2.655, 0.063, None),
    (3.569, 0.603, (1.7042, 57.13)),
    (51.711, 0.049, None),  # 5
    (6.047, 0.269, (1.7294, 26.2)),
    (2.659, 0.226, None),
    (8.268, 0.36, (1.689, 70)),
    (-11.631, 0.573, None),
    (-3.846, 0.361, (1.5061, 40)),  # 10
    (-6.263, 0.453, None),
    (1.267, 0.809, (1.5245, 43.01)),
    (1.063607, 0.581, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.577, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2511, -1.3795345e-02, 1.797136e-03, -1.4119082e-02, 1.4072514e-02, -9.947695e-03, 3.743184e-03, -8.07399e-04),
    3: (3.0739, -2.7810846e-02, -5.0329487e-02, 3.6319176e-02, 4.438993e-03, -1.433415e-02, 2.937153e-03, -1.665699e-03),
    4: (4.3422, 1.5380194e-02, -4.1477989e-02, 6.265747e-03, 4.2688766e-02, -2.424005e-02, -8.68816e-04, 5.09194e-05),
    5: (1419.2, -7.628207e-03, 1.5024957e-02, -1.2525389e-01, 7.6015184e-02, 1.5101292e-02, -1.4897634e-02, 1.83729e-04),
    6: (14.687, -1.1482201e-01, 3.778996e-03, -3.6395986e-02, -3.2701087e-02, 8.6677174e-02, -3.1015526e-02, 6.08231e-04),
    7: (-15.276, -3.1833303e-02, 2.6391562e-02, -1.2984094e-01, 1.9663175e-01, -1.2956189e-01, 3.2536388e-02, -1.02758e-05),
    8: (-89.545, -3.824585e-02, -8.850447e-03, 6.9201053e-02, -6.0993947e-02, -2.654893e-03, 2.698692e-02, -1.0852692e-02),
    9: (59.464, -5.760224e-03, -7.4204065e-02, 1.2749945e-01, -9.6984557e-02, 4.1669139e-02, -7.466824e-03, -2.83466e-04),
    10: (-33.563, 9.5400629e-02, -2.9570379e-01, 3.9699751e-01, -4.3684342e-01, 3.0540014e-01, -1.1612156e-01, 1.7869751e-02),
    11: (8.8623, -1.2466195e-01, 2.090956e-01, -2.6222443e-01, 1.746799e-01, -6.5120826e-02, 1.27e-02, -9.61e-04),
    12: (-6.3942, -1.2466195e-01, 2.9039309e-02, -3.564717e-03, 2.94466e-05, 4.42e-05, 2.45e-06, -1.02e-06),
    13: (-4.3569, -1.2183403e-01, 1.7163201e-02, -2.708513e-03, 1.81292e-04, 2.41e-06, -7.52e-07, 1.23e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10712533B2/embodiment-3")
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


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

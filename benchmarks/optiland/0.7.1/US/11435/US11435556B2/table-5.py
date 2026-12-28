"""US11435556B2/table-5: miniature camera lens, 6 elements, 6.445 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.445 / 2.6
HALF_FIELD = 22.555

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.557, None),  # 1: stop
    (1.52, 0.584, (1.497, 81.61)),
    (8.425, 0.073, None),
    (4.693, 0.595, (1.5444, 55.82)),
    (7.256, 0.125, None),  # 5
    (-22.066, 0.23, (1.661, 20.53)),
    (6.196, 0.353, None),
    (608.436, 0.23, (1.5444, 55.82)),
    (3.026, 0.551, None),
    (18.717, 0.324, (1.661, 20.53)),  # 10
    (-12.727, 1.33, None),
    (-2.834, 0.573, (1.5346, 55.69)),
    (-9.399, 0.392, None),
    (INF, 0.2, (1.5168, 64.17)),
    (INF, 0.126, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.5589, -1.971e-03, 1.3e-02, -1.3777e-02, 1.413e-02, 3.3771e-04, -2.1023e-03, -6.7396e-04),
    3: (-22.736, 1.3278e-02, 6.6551e-02, 2.5837e-02, 1.6685e-03, -1.134e-02, -1.8721e-02, 8.9448e-03),
    4: (7.0944, 2.7108e-02, 8.7334e-02, 2.8573e-02, -2.0355e-02, -1.7339e-02, 3.9062e-03, 1.6154e-03),
    5: (2.0753, -3.7846e-02, -5.2689e-03, 2.6995e-02, -5.7629e-03, -2.9949e-02, 1.8516e-02, 9.7306e-05),
    6: (78.52, -5.0017e-02, 1.3246e-01, -5.4306e-02, -1.728e-02, 8.6862e-02, -1.1775e-01, 5.7268e-02),
    7: (-367.05, 1.1815e-01, -6.3036e-02, 2.9416e-01, 1.4533e-01, -1.016e+00, 1.5316e+00, -7.5827e-01),
    8: (9.9331, -4.0528e-01, 2.8528e-01, 2.9508e-01, -9.5884e-01, 2.929e-02, 1.904e+00, -1.7904e+00),
    9: (-53.733, -1.3805e-01, 1.3709e-01, -2.7432e-03, -2.4657e-02, -1.7144e-02, -6.586e-02, 5.6152e-02),
    10: (89.275, -6.8248e-02, -4.9829e-03, 2.9176e-02, -2.7476e-03, -3.3638e-03, -3.5398e-04, 3.4815e-04),
    11: (-31.771, -4.7467e-02, -1.635e-03, 8.5328e-03, 2.7887e-03, -4.0351e-04, -5.2067e-04, 4.6959e-05),
    12: (-0.1362, -6.3523e-02, 2.9653e-02, -4.9816e-03, -3.7896e-04, 3.8551e-04, -4.7806e-05, 3.5557e-07),
    13: (-6.5245, -1.1238e-01, 4.244e-02, -1.0477e-02, 9.8683e-04, 2.2409e-04, -8.4391e-05, 8.2162e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11435556B2/table-5")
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

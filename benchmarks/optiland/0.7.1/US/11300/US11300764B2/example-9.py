"""US11300764B2/example-9: zoom lens, 14 elements, 16.524 to 68.141 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d23, d25
    1: (16.524, 4.12, 0.8, 17.648, 3.54, 6.481, 16.802),
    2: (34.17, 4.12, 12.584, 8.336, 4.468, 17.463, 16.887),
    3: (68.141, 4.12, 23.745, 1.165, 3.155, 24.384, 26.509),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (0.0, 1.2483959e-05, 5.1148046e-06, -1.7791453e-07, -3.8805889e-08, 1.5642458e-09, 7.1751179e-11, -3.3762849e-12),
    7: (0.0, -2.1822112e-05, 1.2567627e-05, -4.9607841e-07, -1.4624386e-08, 1.1750599e-08, -1.7414577e-10, -1.0037514e-11),
    11: (0.0, -2.4682274e-04, -5.2400186e-06, 3.9026046e-06, -9.7211739e-09, -2.8850749e-08, 1.3812847e-11, 6.7087029e-11),
    12: (0.0, -2.4670708e-04, -5.6908412e-06, 3.7077117e-06, 1.3124815e-11, -3.1460097e-08, 4.0932415e-11, 8.9012201e-11),
    14: (0.0, -8.6565866e-05, 9.8877771e-06, -2.1362462e-06, -8.2316639e-08, 3.3253841e-08, -1.3565995e-09, -2.3862198e-10),
    15: (0.0, -8.0561004e-05, 1.2318453e-05, -3.7643994e-06, 3.1662448e-07, 5.3583168e-09, -4.4399578e-09, 1.9520412e-10),
    19: (0.0, -7.6341409e-05, -1.3773755e-05, 8.4739468e-06, -2.5212635e-06, 3.9874662e-07, -3.2945861e-08, 9.7946305e-10),
    20: (0.0, 1.0148045e-05, 1.0168377e-07, 4.9693136e-06, -1.9345842e-06, 3.0330134e-07, -2.206984e-08, 4.8729525e-10),
}  # fmt: skip


def rows(d5, d12, d20, d23, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (63.32268, 1.5, (1.84666, 23.78)),  # 1
        (39.15094, 5.253, (1.73001, 51.57)),
        (96.46578, 0.15, None),
        (42.55067, 4.863, (1.78112, 49.89)),
        (132.53932, d5, None),  # 5
        (416.72918, 1.5, (1.80139, 45.45)),
        (10.83401, 6.151, None),
        (-37.04296, 0.71, (1.847, 43.3)),
        (416.72918, 3.122, (1.86858, 21.57)),
        (-25.51502, 0.55, None),  # 10
        (-33.55142, 1.2, (1.84701, 43.3)),
        (-85.47266, d12, None),
        (INF, 0.5, None),  # 13: stop
        (18.30004, 4.91, (1.68948, 31.02)),
        (-60.60573, 0.15, None),  # 15
        (68.05349, 0.6, (1.84064, 23.16)),
        (12.81549, 2.135, (1.5274, 52.31)),
        (17.34604, 1.6, None),
        (17.58352, 5.629, (1.497, 81.61)),
        (-16.81802, d20, None),  # 20
        (216.54557, 1.882, (1.85896, 22.73)),
        (-59.49832, 0.61, (1.738, 32.33)),
        (19.04753, d23, None),
        (-112.3476, 4.008, (1.67878, 53.85)),
        (-30.30405, d25, None),  # 25
        (INF, 2.85, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11300764B2/example-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

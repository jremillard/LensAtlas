"""US8369022B2/example-1: zoom lens, 8 elements, 3.805 to 10.46 mm, f/2.88 to 5.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d4, d7, d14, d16, d18
    1: (3.805, 2.875, 0.6, 5.503, 3.258, 0.902, 0.4998),
    2: (6.317, 3.872, 1.386, 2.461, 3.421, 2.994, 0.4993),
    3: (10.46, 5.013, 0.6, 0.5, 4.693, 4.47, 0.4975),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    9: (0.0, -0.0010044, -0.0012825, 0.00092072, -0.00036873, 7.663e-05, -6.5788e-06),
    10: (0.0, 0.0028567, -0.0015447, 0.0011243, -0.00043896, 8.6612e-05, -6.9291e-06),
    15: (0.0, 0.0063242, 0.00050424, -0.00010047, 6.9088e-05, -1.3025e-05, 3.6981e-07),
    16: (0.0, 0.00082108, 2.542e-06, -9.3843e-06, -3.4472e-06, 2.8546e-06, -4.5345e-07),
}  # fmt: skip


def rows(d4, d7, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (6.721, 0.6, (1.94595, 17.98)),  # 1
        (3.949, 1.433, None),
        (INF, 5.452, (1.84666, 23.78)),
        (INF, d4, None),
        (-16.659, 0.6, (1.7725, 49.65)),  # 5
        (4.547, 0.918, (1.92286, 20.88)),
        (17.317, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.715, 1.695, (1.58311, 59.46)),
        (-6.965, 0.1, None),  # 10
        (12.801, 1.391, (1.497, 81.61)),
        (-6.327, 0.6, (1.834, 37.35)),
        (3.667, 2.148, (1.497, 81.61)),
        (-4.136, d14, None),
        (-2.786, 0.6, (1.53048, 55.72)),  # 15
        (-9.115, d16, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8369022B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

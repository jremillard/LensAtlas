"""US12809140B2/example-2: zoom lens, 18 elements, 47.86 to 126.32 mm, f/2.88 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d20, d25
    1: (47.86, 2.88, 1.3002, 24.4848, 2.0002, 4.9796),
    2: (73.67, 2.88, 15.0157, 15.8924, 2.0238, 11.6742),
    3: (126.32, 3.0, 25.3602, 2.9527, 1.972, 27.4689),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    6: (0.0, -2.4717499e-05, 0.0, 3.2371583e-08, 0.0, 9.4758912e-11, 0.0, -6.1550357e-13, 0.0, 6.8071301e-16, 0.0, 2.3535216e-18, 0.0, -4.7952669e-21),
    7: (0.0, -2.7914908e-05, 0.0, 3.207254e-08, 0.0, 7.085627e-11, 0.0, -1.7639044e-13, 0.0, -3.0934128e-15, 0.0, 1.617577e-17, 0.0, -2.2837461e-20),
    14: (0.0, -1.9991725e-05, 3.947322e-07, 4.010144e-10, -5.8286894e-09, -7.2472936e-11, 3.7981637e-11, 3.351868e-14, -8.6019873e-14, -4.0916219e-15, -3.8201194e-17, 9.3069142e-18, 1.3447988e-18, -8.4447948e-20),
    15: (0.0, 4.7723918e-06, 9.4694434e-07, -7.7926531e-08, -3.8825404e-10, 2.638721e-10, -2.2845663e-13, 2.56719e-13, -1.3326688e-13, 9.5301147e-15, 1.3717897e-16, -2.8716969e-17, -1.3403056e-18, 9.318543e-20),
    26: (0.0, 8.9298812e-06, 0.0, 9.6757143e-09, 0.0, -2.4229924e-10, 0.0, 2.5909688e-12, 0.0, -9.2489763e-15, 0.0, 5.1132243e-18, 0.0, 1.7362599e-20),
    27: (0.0, 2.0012141e-05, 0.0, -3.1775156e-09, 0.0, 2.5458814e-11, 0.0, -1.5453938e-15, 0.0, 9.9601984e-15, 0.0, -7.6097389e-17, 0.0, 1.501701e-19),
}  # fmt: skip


def rows(d5, d12, d20, d25):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (101.6291, 2.2498, (1.7495, 35.33)),  # 1
        (66.5974, 7.0198, (1.497, 81.54)),
        (-724.552, 0.2002, None),
        (89.2447, 6.7998, (1.43875, 94.66)),
        (-415.4053, d5, None),  # 5
        (48.8253, 1.4998, (1.51633, 64.06)),
        (33.02, 4.0002, None),
        (-117.4667, 1.3098, (1.497, 81.54)),
        (41.8875, 3.4998, (1.89286, 20.36)),
        (67.3213, 17.1299, None),  # 10
        (-41.8005, 1.0998, (1.72916, 54.68)),
        (685.6389, d12, None),
        (INF, 1.2998, None),  # 13: stop
        (42.7676, 4.4998, (1.4971, 81.56)),
        (-38.7584, 0.1998, None),  # 15
        (44.6279, 5.0098, (1.43875, 94.66)),
        (-92.6481, 1.0853, (2.1042, 17.02)),
        (-316.7705, 0.1, None),
        (94.5639, 6.0568, (1.497, 81.54)),
        (-26.9042, d20, None),  # 20
        (-99.7889, 3.4998, (2.0509, 26.94)),
        (-40.9244, 0.9598, (1.72916, 54.68)),
        (24.0712, 2.4999, None),
        (75.6605, 1.0, (1.72916, 54.68)),
        (32.4346, d25, None),  # 25
        (25.7981, 3.0, (2.00178, 19.32)),
        (31.0914, 8.6941, None),
        (657.9443, 3.5185, (1.881, 40.14)),
        (-50.8129, 0.0998, None),
        (61.7795, 4.0, (2.00069, 25.46)),  # 30
        (518.6742, 1.0102, (1.85896, 22.73)),
        (26.7314, 19.0536, None),
        (INF, 2.85, (1.54763, 54.98)),
        (INF, 1.0205, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
print(json.dumps(out))

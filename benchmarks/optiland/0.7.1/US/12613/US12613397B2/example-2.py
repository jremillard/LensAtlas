"""US12613397B2/example-2: camera lens, 14 elements, 56.71 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 56.71 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2683436.0484, 1.7, (1.59551, 39.22)),  # 1
    (52.1606, 3.5004, None),
    (54.7868, 3.3143, (1.95375, 32.32)),
    (86.595, 13.91, None),
    (54.0068, 4.0585, (2.0509, 26.94)),  # 5
    (379.3274, 1.2366, None),
    (44.3002, 5.3152, (1.55032, 75.5)),
    (-258.607, 1.3, (1.7888, 28.43)),
    (44.3711, 4.9717, None),
    (INF, 9.3781, None),  # 10: stop
    (-63.6932, 2.3967, (1.76709, 49.2)),
    (-34.8945, 0.7845, None),
    (-34.818, 1.3, (1.6398, 34.57)),
    (23.387, 11.8713, (1.59282, 68.62)),
    (-28.3235, 0.7021, None),  # 15
    (-27.2683, 1.22, (1.7888, 28.43)),
    (58.4149, 7.2942, (2.00069, 25.46)),
    (-41.3633, 2.27, None),
    (79.5623, 7.5595, (1.8707, 40.73)),
    (-46.4033, 1.42, (1.61293, 36.96)),  # 20
    (47.7818, 5.1816, None),
    (-111.5723, 1.3001, (1.51742, 52.15)),
    (-1052.3824, 4.9454, None),
    (-333.2323, 3.389, (1.68948, 31.02)),
    (INF, 17.4405, None),  # 25
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0974, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    11: (0.0, -1.1091221e-05, -4.602295e-08, 1.1393622e-09, -2.1623271e-11, 2.5734564e-13, -1.8879788e-15, 8.3591694e-18, -2.0516029e-20, 2.1467541e-23),
    12: (0.0, -4.1964228e-06, -4.5023683e-08, 1.2711518e-09, -2.4905329e-11, 3.0059308e-13, -2.2136739e-15, 9.7594212e-18, -2.3703306e-20, 2.4425649e-23),
    24: (0.0, -2.7093576e-05, -6.8177977e-08, 9.5883694e-10, -8.7439882e-12, 5.0516402e-14, -1.8307996e-16, 3.9939745e-19, -4.712995e-22, 2.276122e-25),
    25: (0.0, -2.2645761e-05, -8.2927276e-08, 1.0710957e-09, -7.7997014e-12, 3.5709746e-14, -1.0194324e-16, 1.7448327e-19, -1.6083342e-22, 5.9854428e-26),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12613397B2/example-2")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))

"""US12809140B2/example-5: zoom lens, 18 elements, 51.65 to 136.33 mm, f/2.88 to 2.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d26
    1: (51.65, 2.88, 1.9931, 16.77, 1.9998, 4.9927),
    2: (79.51, 2.88, 25.0861, 10.7082, 2.5241, 10.9289),
    3: (136.33, 2.91, 48.892, 2.9828, 2.7974, 16.6193),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    12: (0.0, 4.5449921e-06, 0.0, -9.9406226e-09, 0.0, 2.725164e-10, 0.0, -3.1089106e-12, 0.0, 1.0395367e-14, 0.0, 1.3435914e-17, 0.0, -9.0724063e-20),
    13: (0.0, -9.8866047e-07, 0.0, 3.5920253e-09, 0.0, -2.6491626e-11, 0.0, -3.1607974e-14, 0.0, -2.252229e-15, 0.0, 2.1280859e-17, 0.0, -4.68939e-20),
    15: (0.0, -1.6902979e-05, 1.3079661e-07, -4.7883043e-09, -1.7415163e-10, 4.1530893e-11, 3.7737266e-12, -3.7786752e-13, -1.8039123e-14, 4.9885086e-16, -6.1316468e-17, 9.4197606e-18, 4.7387715e-19, -5.6147089e-20),
    16: (0.0, 1.5834113e-05, 6.8571048e-08, -1.2607713e-09, -1.6764941e-10, 2.8625926e-11, 3.9850437e-12, -1.9096682e-13, 5.1645811e-16, -1.1714858e-15, -2.4405235e-17, 4.5268823e-18, 8.095569e-19, -5.8881217e-20),
    27: (0.0, -1.5167055e-06, 0.0, -5.8734252e-08, 0.0, 4.1850902e-11, 0.0, 3.2827873e-13, 0.0, -8.3498646e-16, 0.0, -1.2639034e-18, 0.0, -6.0077084e-21),
    28: (0.0, -5.0054577e-06, 0.0, -7.0263956e-08, 0.0, 8.835424e-11, 0.0, 4.001819e-13, 0.0, -9.6796262e-16, 0.0, -4.3500969e-18, 0.0, 8.5162979e-23),
}  # fmt: skip


def rows(d5, d13, d21, d26):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (101.6299, 2.2498, (1.8061, 33.27)),  # 1
        (64.0986, 7.0198, (1.497, 81.54)),
        (309.4385, 0.1998, None),
        (81.3138, 6.7998, (1.43875, 94.66)),
        (22235.9155, d5, None),  # 5
        (35.6996, 3.6492, (1.80809, 22.76)),
        (126.6377, 1.1098, (1.6516, 58.54)),
        (21.4125, 6.2653, None),
        (-129.1274, 1.3098, (1.78472, 25.68)),
        (23.7538, 3.4998, (2.0509, 26.94)),  # 10
        (116.9497, 12.144, None),
        (-29.383, 1.0998, (1.51633, 64.06)),
        (86.1432, d13, None),
        (INF, 1.2998, None),  # 14: stop
        (37.1871, 6.3071, (1.4971, 81.56)),  # 15
        (-37.0608, 0.2736, None),
        (85.1295, 8.2386, (1.43875, 94.66)),
        (-24.9998, 1.0165, (1.98613, 16.48)),
        (-30.3607, 0.1, None),
        (171.4293, 5.3648, (1.497, 81.54)),  # 20
        (-34.5797, d21, None),
        (-65.8345, 3.3592, (1.98613, 16.48)),
        (-40.1462, 0.96, (1.51742, 52.43)),
        (20.1497, 3.0, None),
        (61.1951, 0.9998, (1.72916, 54.68)),  # 25
        (24.3224, d26, None),
        (22.0371, 5.0332, (1.51633, 64.06)),
        (26.9355, 2.7294, None),
        (140.764, 1.7142, (1.95375, 32.32)),
        (22.8133, 10.0102, (1.6398, 34.47)),  # 30
        (-40.0952, 25.0219, None),
        (INF, 2.85, (1.54763, 54.98)),
        (INF, 1.006, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-5")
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
print(json.dumps(out))

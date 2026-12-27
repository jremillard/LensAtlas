"""US12411313B2/example-11: wide-angle lens, 17 elements, 10.32 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 10.32 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.0858, 1.1797, (1.85686, 42.31)),  # 1
    (18.5395, 4.7264, None),
    (49.7638, 1.9735, (1.7848, 49.52)),
    (12.1746, 8.0654, None),
    (-666.3028, 2.0094, (1.60089, 61.12)),  # 5
    (15.4101, 10.4619, (1.70802, 29.6)),
    (-12.5761, 1.2309, (2, 25.51)),
    (-19.9587, 0.6308, None),
    (-15.6825, 4.6725, (1.51671, 51.87)),
    (-10.2198, 1.2117, (1.99809, 28.19)),  # 10
    (-16.9028, 0.4114, None),
    (-21.7246, 5.0763, (2.00003, 21.49)),
    (-17.9835, 1.0, None),
    (INF, 3.5914, None),  # 14: stop
    (81.9033, 8.18, (1.5798, 68.31)),  # 15
    (-13.8133, 1.2276, (1.8055, 28.08)),
    (-26.4266, 0.4453, None),
    (-39.1591, 6.1532, (1.624, 60.18)),
    (-9.0146, 1.1768, (1.8979, 26.52)),
    (-37.1012, 0.0219, None),  # 20
    (-63.7928, 2.0144, (1.65052, 57.52)),
    (-19.2222, 1.2713, (1.99986, 16.29)),
    (-14.4734, 1.1727, None),
    (-434.1767, 1.3447, (1.84759, 41.8)),
    (141.4486, 10.0172, None),  # 25
    (-43.2486, 5.676, (1.43299, 91.45)),
    (-14.7781, 1.3194, None),
    (-6.3477, 1.9885, (1.84182, 43.82)),
    (-7.4994, 6.4058, None),
    (INF, 2.85, (1.5168, 64.2)),  # 30
    (INF, 1.0311, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (2.3416686, 0.0, 1.1118298e-04, -1.0783392e-05, 5.7258725e-07, -2.952413e-08, -1.836592e-09, 4.1223739e-10, -1.4908759e-11, -1.9604909e-13, -2.7571925e-14, 3.4739076e-15, -2.4410801e-18, -6.6273912e-18, 1.4554886e-19),
    4: (-4.6065691, 0.0, 4.0271245e-04, -1.3302149e-05, -1.2122357e-06, 9.1725087e-09, 6.1690378e-09, 1.7528537e-10, -1.6129369e-11, -1.5182761e-12, -2.9032511e-13, 5.1530748e-14, -2.5734087e-15, 3.5156948e-17, -3.8175895e-19),
    9: (-3.9184652, 0.0, -1.3166276e-04, 3.734502e-06, -1.3434206e-06, 4.0195013e-07, -3.2571444e-08, -2.2850988e-09, 3.719199e-10, 3.8205994e-11, -6.5378135e-12, -2.024025e-13, 7.3933018e-14, -4.3079803e-15, 9.6564449e-17),
    24: (-24838.072, -1.6899184e-19, -2.5200507e-04, -1.235368e-05, 5.2197372e-06, -2.7764206e-07, -9.2663179e-08, 9.7576564e-09, 1.0445382e-09, -1.3147639e-10, -8.3476876e-12, 9.5448631e-13, 3.7135581e-14, -2.469989e-15, -9.8790248e-17),
    25: (-6.2967877, -6.7005755e-19, -2.0250482e-04, -1.5474752e-05, 5.7379218e-06, -6.4866156e-07, -4.4962421e-10, 5.550579e-09, 7.0311721e-11, -5.9844854e-11, -4.7111959e-13, 4.1928195e-13, -1.3442229e-14, 7.9870454e-16, -7.233601e-17),
    28: (-0.7353422, 8.6691766e-19, 2.7496602e-05, 1.5406111e-04, 2.9206245e-06, -2.8206388e-06, 1.4874878e-08, 3.2444867e-08, -1.1513695e-09, -2.3313452e-10, 1.3541451e-11, 9.9115918e-13, -6.6756091e-14, -1.9569681e-15, 1.2682773e-16),
    29: (-1.20043733, 0.0, 8.9502349e-05, 2.0350561e-05, 1.6721085e-05, -1.5988787e-06, -2.9073343e-07, 4.7742316e-08, 1.1685092e-09, -6.4602384e-10, 1.7419788e-11, 4.0167119e-12, -1.9706429e-13, -9.4183252e-15, 5.7182445e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411313B2/example-11")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))

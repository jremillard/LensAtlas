"""Wide projection zoom with an intermediate image, 7.25 to 7.77 mm, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 39
EPD = 0.36  # no value depends on it
DISTANCE = 1066.0  # of the object

POSITIONS = {  # d30, d36, d45, d51, d53
    1: (49.7749, 2.0, 12.7087, 15.32, 1.01163),
    2: (46.9581, 4.8168, 12.5347, 15.4939, 1.02116),
    3: (43.7513, 8.0236, 12.2749, 15.7538, 1.02339),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -1.80686e-05, -1.2426e-06, 2.82728e-08, -4.68886e-11, -3.14281e-12, 3.69704e-15, 4.05487e-16, -2.70992e-18),
    2: (-1.29848, 9.60558e-06, -2.58551e-06, 8.15356e-09, 2.89291e-10, 7.31407e-14, -1.40654e-14, -2.0574e-16, 1.87867e-18),
    9: (0.0, 0.0, 2.17129e-05, 0.0, 2.20039e-07, 0.0, -6.23863e-10, 0.0, 1.23212e-12),
    10: (0.0, 0.0, 2.79313e-05, 0.0, 1.44206e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius, thickness, index."""
    return [
        (88.4373, 10.0, 1.5094),  # 1
        (30.9881, 21.9504, None),
        (56.0441, 3.5, 1.8042),
        (36.6233, 9.1404, None),
        (55.7315, 2.5, 1.7433),  # 5
        (26.5522, 16.2521, None),
        (-105.6152, 23.2842, 1.5927),
        (-97.6561, 10.0617, None),
        (-15.126, 3.969, 1.58699),
        (-17.256, 0.2, None),  # 10
        (-104.2125, 8.3662, 1.497),
        (-20.2412, 0.2, None),
        (-28.559, 2.5, 1.86966),
        (848.4158, 0.2368, None),
        (1747.458, 10.9033, 1.497),  # 15
        (-31.0614, 1.5947, None),
        (-104.6603, 5.9405, 1.48749),
        (-52.6383, 4.3726, None),
        (1915.3472, 9.6134, 1.497),
        (-70.7317, 66.7871, None),  # 20
        (137.3675, 11.5382, 1.92286),
        (-372.1082, 0.2, None),
        (40.9276, 12.3527, 1.92286),
        (59.3541, 20.4302, None),
        (669.3086, 3.0276, 1.7725),  # 25
        (36.7106, 13.2134, None),
        (-371.4431, 2.5, 1.6968),
        (102.0336, 22.6205, None),
        (-159.4329, 7.0775, 1.86966),
        (-57.6081, d30, None),  # 30
        (466.1045, 7.8875, 1.6968),
        (-53.9373, 0.2, None),
        (-54.2891, 1.5, 1.738),
        (-143.1936, 13.9585, None),
        (354.8212, 3.5832, 1.59282),  # 35
        (-138.1142, d36, None),
        (27.9899, 8.4539, 1.5927),
        (-196.9477, 0.2, None),
        (INF, 0.6992, None),
        (-223.4615, 2.0, 1.673),  # 40
        (23.8058, 10.224, None),
        (-32.3148, 2.0, 1.673),
        (63.3378, 0.4929, None),
        (77.0198, 7.2285, 1.437),
        (-33.8748, d45, None),  # 45
        (78.2122, 9.2886, 1.497),
        (-70.3638, 4.7595, None),
        (43.6155, 2.5, 1.62299),
        (36.624, 6.1293, None),
        (45.6907, 12.0085, 1.437),  # 50
        (-149.983, d51, None),
        (INF, 41.75, 1.5168),
        (INF, d53, None),  # 53
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12379579B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))

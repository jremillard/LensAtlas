"""Zoom lens, 17 elements, 14.4 to 27.4 mm, f/2.92 to 2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.72  # no value depends on it

POSITIONS = {  # d10, d17, d18, d24, d32
    1: (36.783, 2.0, 2.687, 18.377, 38.139752),
    2: (25.663, 5.556, 4.408, 14.01, 40.784898),
    3: (1.7, 17.491, 3.164, 1.7, 54.435585),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.8751, -3.97515e-06, -3.16906e-09, 1.82067e-12),
    6: (0.1551, 5.929e-06, 1.4382e-09, 0.0),
    25: (-0.5068, 2.957e-06, 0.0, 0.0),
    32: (-0.219, 1.0231e-05, 8.43261e-09, 0.0),
}  # fmt: skip


def rows(d10, d17, d18, d24, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (60.0, 3.0, 1.804),  # 1
        (33.0, 7.275, None),
        (41.80774, 2.8, 1.6935),
        (22.41099, 8.629, None),
        (65.6349, 1.9, 1.741),  # 5
        (33.83467, 13.874, None),
        (-79.77665, 2.0, 1.59319),
        (59.40503, 4.0, None),
        (57.71052, 6.283, 1.883),
        (-624.68766, d10, None),  # 10
        (88.00189, 1.15, 1.7725),
        (28.92756, 5.218, 1.48749),
        (-237.39954, 0.2, None),
        (62.41514, 2.57, 1.59349),
        (436.07106, 7.583, None),  # 15
        (-660.09319, 2.088, 1.7725),
        (-89.226, d17, None),
        (INF, d18, None),
        (-61.76466, 1.15, 1.6779),
        (-91.96957, 2.5, None),  # 20
        (-127.4479, 1.15, 1.72916),
        (82.89939, 1.024, None),
        (76.38005, 2.134, 1.84666),
        (284.40987, d24, None),
        (32.48939, 4.642, 1.55332),  # 25
        (-824.47129, 0.6, None),
        (32.14197, 1.15, 1.816),
        (18.55, 9.23, 1.497),
        (-43.54574, 0.2, None),
        (-56.26075, 1.15, 1.883),  # 30
        (23.24938, 7.318, 1.59319),
        (-55.62584, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11448893B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

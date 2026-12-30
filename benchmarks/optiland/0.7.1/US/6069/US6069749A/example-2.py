"""Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 54.081  # of the object

ROWS = [  # radius, thickness, index
    (398.3485, 28.311, 1.56033),  # 1
    (-152.8815, 2.063, None),
    (-173.203, 20.0, 1.56033),
    (-326.9423, 11.213, None),
    (-170.2973, 20.0, 1.56033),  # 5
    (362.9306, 25.513, None),
    (-138.0061, 20.0, 1.56033),
    (1892.01, 27.294, None),
    (-161.4599, 20.0, 1.56033),
    (-198.3378, 1.184, None),  # 10
    (-828.9687, 28.894, 1.56033),
    (-249.2427, 0.5, None),
    (-23177.5408, 35.081, 1.56033),
    (-317.2272, 0.5, None),
    (1512.1115, 33.664, 1.56033),  # 15
    (-483.6264, 130.0, None),
    (INF, -120.0, "mirror"),
    (796.8761, -20.0, 1.56033),
    (450.3279, -70.0, None),
    (INF, -95.0, 1.56033),  # 20
    (INF, 95.0, "mirror"),
    (INF, 7.148, None),
    (-959.9139, 20.0, 1.56033),
    (449.7724, 23.26, None),
    (-657.1603, -23.26, "mirror"),  # 25
    (449.7724, -20.0, 1.56033),
    (-959.9139, -7.148, None),
    (INF, -95.0, 1.56033),
    (INF, -95.0, 1.56033),
    (INF, -12.646, None),  # 30
    (-554.2348, -20.0, 1.56033),
    (-210.2061, -10.431, None),
    (-309.6006, -42.056, 1.50146),
    (273.3497, -8.063, None),
    (205.2258, -48.157, 1.56033),  # 35
    (2137.1537, -0.5, None),
    (-530.138, -28.399, 1.56033),
    (3747.0381, -10.0, None),
    (INF, -10.0, None),
    (-1094.8819, -34.8, 1.50146),  # 40
    (261.4998, -7.426, None),
    (210.046, -25.0, 1.56033),
    (-960.1124, -0.5, None),
    (-641.9375, -35.113, 1.50146),
    (372.0247, -0.5, None),  # 45
    (6632.0219, -25.0, 1.56033),
    (-428.2145, -0.5, None),
    (-427.645, -41.337, 1.50146),
    (348.6989, -0.5, None),
    (-297.7933, -29.818, 1.50146),  # 50
    (2122.4873, -0.5, None),
    (-133.2424, -45.8, 1.50146),
    (-638.3334, -8.952, None),
    (1231.5328, -50.0, 1.56033),
    (1848.6592, -0.5, None),  # 55
    (-320.7237, -50.0, 1.56033),
    (-705.3151, -15.167, None),  # 57
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069749A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))

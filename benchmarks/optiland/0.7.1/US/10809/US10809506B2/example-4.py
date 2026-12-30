"""Ultra-short-throw projection lens with three mirrors, f/2.4, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.21  # no value depends on it

POSITIONS = {  # object distance, d1, d2, d3, d7
    1: (580.0, -64.474, 64.474, -77.509, -25.171),
    2: (465.7, -64.679, 64.679, -77.68, -25.001),
    3: (768.7, -64.276, 64.276, -77.342, -25.338),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-0.6076695396, 3.944221210267e-07, -4.169951992823e-07, 5.393468241614e-08, -3.634259326094e-09, 9.643643063214e-11, 4.286587913897e-13, -7.044195654675e-14, 7.819964846115e-16, 1.58202637898e-17, -3.080992623918e-19, -1.133238595536e-21, 4.180920329573e-23, -1.172837576461e-26, -1.88993218653e-27),
    2: (2.4506584053, -5.339668838777e-05, 3.720560525009e-05, -5.450647646924e-06, 5.773152441655e-07, -2.130869205051e-08, -1.329825716005e-09, 1.484226598521e-10, -1.829715792622e-12, -2.642303629467e-13, 8.270732942295e-15, 1.817034929865e-16, -8.658387209083e-18, -3.592032671207e-20, 2.945041037161e-21),
    3: (-0.6076695396, 3.944221210267e-07, -4.169951992823e-07, 5.393468241614e-08, -3.634259326094e-09, 9.643643063214e-11, 4.286587913897e-13, -7.044195654675e-14, 7.819964846115e-16, 1.58202637898e-17, -3.080992623918e-19, -1.133238595536e-21, 4.180920329573e-23, -1.172837576461e-26, -1.88993218653e-27),
}  # fmt: skip


def rows(d1, d2, d3, d7):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-56.19, d1, "mirror"),  # 1
        (-49.21, d2, "mirror"),
        (-56.19, d3, "mirror"),
        (50.6514, -1.5005, 1.8919),
        (-105.025, -3.3812, None),  # 5
        (45.6015, -4.1824, 1.48749),
        (19.6223, d7, None),
        (-50.8901, -5.3322, 1.56732),
        (61.3088, -10.6955, None),
        (INF, -11.7386, None),  # 10
        (-65.8624, -4.9523, 1.497),
        (24.276, -1.2001, 1.80518),
        (104.1112, -30.0, None),
        (-67.3837, -5.5462, 1.6516),
        (73.6806, -12.0, None),  # 15
        (INF, -26.05, 1.5168),
        (INF, -0.2023, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10809506B2/example-4")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))

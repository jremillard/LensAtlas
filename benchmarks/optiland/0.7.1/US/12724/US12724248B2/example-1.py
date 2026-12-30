"""Zoom lens, 20 elements, 72.1 to 194 mm, f/2.91 to 2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d7, d10, d12, d26, d30, d32, d38
    1: (24.7766, 2.0, 16.5679, 39.4276, 23.4999, 9.0036, 11.0632, 6.0146, 1.001581),
    2: (40.8304, 36.6277, 12.1976, 16.4079, 16.2637, 7.6236, 11.0431, 7.4133, 1.001739),
    3: (66.4384, 68.5506, 8.0959, 1.0, 3.8477, 3.0, 20.0809, 3.0011, 1.001979),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    14: (0.0, -1.70699e-06, -9.83571e-10, -1.48085e-12, 2.58015e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -2.05493e-06, 1.55966e-08, -2.58234e-10, 2.85196e-12, -2.04687e-14, 9.26512e-17, -2.51983e-19, 3.72342e-22, -2.27627e-25),
    25: (5.73849, -6.68946e-06, 6.52223e-09, -4.7766e-11, 1.22707e-13, -1.23679e-16, 0.0, 0.0, 0.0, 0.0),
    26: (-0.04777, 5.98132e-07, 3.49487e-09, -2.96468e-11, 7.5959e-14, -6.8443e-17, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d10, d12, d26, d30, d32, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (204.5881, 2.0, 1.7859),  # 1
        (100.7496, 8.2048, 1.437),
        (-580.7362, 0.187, None),
        (85.9171, 8.145, 1.437),
        (-41123.6542, d5, None),  # 5
        (200.2421, 1.5, 1.437),
        (41.4556, d7, None),
        (-90.8162, 1.1, 1.55032),
        (61.0863, 2.2411, 1.85883),
        (111.1309, d10, None),  # 10
        (49.2382, 2.7307, 1.8707),
        (87.0547, d12, None),
        (INF, 1.201, None),
        (54.8111, 3.6155, 1.8061),
        (133.7051, 0.9441, None),  # 15
        (64.7697, 1.05, 1.8061),
        (27.869, 7.1018, 1.437),
        (123138.0915, 2.6175, None),
        (-86.3491, 2.2798, 1.80809),
        (-49.4003, 1.69, 1.6935),  # 20
        (72.9054, 1.4361, None),
        (43.1721, 8.0877, 1.437),
        (-42.3401, 1.05, 1.85451),
        (-5373.3673, 0.8069, None),
        (71.0779, 6.351, 1.7645),  # 25
        (-51.6774, d26, None),
        (-361.8675, 2.0048, 1.86966),
        (-88.3811, 0.15, None),
        (425.009, 0.8, 1.755),
        (31.9317, d30, None),  # 30
        (52.9222, 5.8799, 1.651),
        (-93.436, d32, None),
        (-135.9088, 1.0, 1.437),
        (55.0218, 6.3943, None),
        (-36.614, 1.0, 1.497),  # 35
        (-116.6815, 29.351, None),
        (INF, 2.5, 1.5168),
        (INF, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12724248B2/example-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=16.465)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

"""Camera lens, 13 elements, 51.6 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 27.8919

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.74106e-07, -3.40824e-10, 2.15394e-12, -1.54492e-15),
    16: (0.0, -1.95205e-07, 1.94342e-08, -8.61846e-11, -2.07763e-13),
    17: (0.0, 1.47643e-05, 2.08671e-08, 8.44852e-11, -6.9321e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-48.06457, 2.0, 1.6727),  # 1
    (50.03333, 2.861, 1.94595),
    (105.0, 2.805, None),
    (-226.31231, 6.827, 1.72916),
    (-47.98013, 0.644, None),  # 5
    (36.6491, 0.1, 1.56093),
    (36.85687, 5.622, 1.804),
    (217.9278, 0.2, None),
    (28.49361, 7.332, 1.59319),
    (-161.37986, 1.5, 1.64769),  # 10
    (20.99038, 5.164, None),
    (INF, 10.32, None),
    (INF, 2.7, None),
    (-23.41799, 1.1, 1.64769),
    (998.77224, 0.2, None),  # 15
    (85.12299, 5.0, 1.77377),
    (-35.29338, 2.485, None),
    (-73.80381, 6.4, 1.49782),
    (-23.23519, 6.356, None),
    (-177.7544, 2.927, 1.94595),  # 20
    (-63.69645, 1.9, 1.64769),
    (-482.01125, 2.887, None),
    (-50.20764, 1.9, 1.64769),
    (INF, 10.5, None),
    (INF, 1.6, 1.5168),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12455430B2/example-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[22:-1])
lens = build(ROWS, angle=22.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

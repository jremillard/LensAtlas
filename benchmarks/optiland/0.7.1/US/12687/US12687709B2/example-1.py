"""Camera lens, 16 elements, 102.86 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 35.5917

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    27: (0.0, 9.61768e-06, 1.56877e-08, -4.92862e-11, 1.29299e-13, -7.4654e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1598.6404, 3.33, 1.83481),  # 1
    (-179.4707, 0.2, None),
    (80.9451, 1.2, 1.85451),
    (38.973, 7.07, 1.59319),
    (865.5813, 0.2, None),  # 5
    (47.0836, 4.57, 1.59319),
    (210.081, 3.662, None),
    (-242.9579, 1.1, 1.5186),
    (48.3271, 1.613, None),
    (122.3852, 1.1, 1.72047),  # 10
    (28.609, 2.66, 1.94595),
    (44.8866, 25.484, None),
    (INF, 24.986, None),
    (85.768, 2.4, 1.83481),
    (-644.4854, 0.2, None),  # 15
    (79.2129, 1.1, 1.85451),
    (32.895, 5.48, 1.59319),
    (-109.8711, 2.206, None),
    (163.4895, 1.1, 1.95375),
    (45.674, 1.84, None),  # 20
    (85.0464, 1.1, 1.5186),
    (23.897, 3.21, 1.94595),
    (29.2234, 2.983, None),
    (34.9435, 1.5, 2.00069),
    (21.6656, 8.8, 1.8044),  # 25
    (250.8917, 21.97, None),
    (-26.4605, 1.53, 1.5168),
    (-47.3182, 16.782085, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12687709B2/example-1")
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
out["bf"] = focus(lens)
lens = build(ROWS, angle=12.03)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

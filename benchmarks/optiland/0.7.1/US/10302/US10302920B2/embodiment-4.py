"""Camera lens for visible and infrared light, 6 elements, 3.494 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.94111

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0001631296, -1.544068e-07, 0.0),
    2: (0.0, -0.0005562694, -9.346227e-10, -3.849725e-17),
    3: (0.0, -0.000417167, 1.821172e-05, -4.532436e-07),
    4: (0.0, 0.001620696, -1.242134e-05, 1.397579e-05),
    6: (0.0, 0.001021772, -0.0001492844, 1.119642e-05),
    7: (0.0, 0.000579822, 2.459098e-05, 5.600989e-07),
    8: (0.0, -0.001141554, 2.801288e-05, -2.012977e-07),
    9: (0.0, 0.0007890995, -1.653208e-05, 7.993127e-07),
    10: (0.0, 0.001764937, -2.579581e-05, -3.217421e-07),
    11: (0.0, 0.0005240971, -2.63067e-05, 2.372252e-06),
    12: (0.0, -0.00159447, 0.0001114888, -3.65426e-07),
    13: (0.0, -0.0005248986, 8.623637e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (47.83874974, 2.0, 1.702),  # 1
    (5.093998161, 4.604, None),
    (-62.47132045, 9.008, 2.002),
    (-51.49724991, 0.2, None),
    (INF, 0.525, None),  # 5
    (-8.49338434, 3.782, 1.497),
    (-4.219891859, 0.2, None),
    (14.73946027, 4.956, 1.497),
    (-6.43052881, 0.2, None),
    (-80.76094682, 4.449, 1.497),  # 10
    (-6.067266679, 0.101, None),
    (-6.432499639, 2.0, 2.002),
    (-161.8418547, 0.975, None),
    (INF, 1.2, 1.517),
    (INF, 0.8, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10302920B2/embodiment-4")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=80.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

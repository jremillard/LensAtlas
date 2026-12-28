"""US11567303B2/embodiment-1: miniature camera lens, 5 elements, 6.665 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.665 / 2.42
HALF_FIELD = 16.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.57, None),  # 1: stop
    (1.82, 0.948, (1.5444, 55.82)),
    (-36.706, 0.128, None),
    (-140.049, 0.306, (1.661, 20.53)),
    (3.323, 1.099, None),  # 5
    (3.633, 0.394, (1.661, 20.53)),
    (5.479, 0.65, None),
    (-1012.696, 0.508, (1.5444, 55.82)),
    (2.618, 0.58, None),
    (-19.399, 0.993, (1.5444, 55.82)),  # 10
    (-6.644, 0.065, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.521, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.055863, -3.4947e-03, 4.954e-03, -7.2513e-03, 4.1792e-03, -3.851e-04, -3.5755e-04, 2.9529e-05),
    3: (48.796, 2.4033e-02, -4.1666e-03, 5.6823e-03, -1.9814e-03, 8.6482e-05, -9.6068e-04, 3.7722e-04),
    4: (150.56, 1.3953e-02, 6.4358e-03, 4.2012e-03, -1.6216e-03, -6.8356e-04, -3.4753e-04, 3.6135e-04),
    5: (6.4323, -1.9233e-02, 1.3209e-02, 1.0112e-03, -5.774e-03, 4.0708e-03, 2.8014e-03, -2.6787e-03),
    6: (-6.1603, -1.225e-02, 1.0753e-02, 4.1609e-03, 7.4154e-03, -1.5773e-03, -1.699e-03, 5.5426e-04),
    7: (-31.121, -1.3936e-02, 2.3955e-02, -9.6348e-03, 2.5589e-02, 4.9157e-05, -1.1342e-02, 4.8122e-03),
    8: (150.05, -2.0691e-01, 5.7083e-02, 1.6983e-02, -1.366e-02, -1.1106e-04, -6.657e-04, 4.877e-04),
    9: (-16.386, -9.7792e-02, 3.6698e-02, 1.7589e-03, -3.5986e-03, -5.8718e-04, 5.9875e-04, -8.5179e-05),
    10: (34.246, -4.4381e-02, 7.9819e-03, -3.6058e-04, -3.1243e-05, 4.4113e-05, 1.5333e-06, -5.0494e-07),
    11: (-57.423, -6.1392e-02, 1.2297e-02, -2.4687e-03, 1.2786e-04, -5.6115e-07, -3.9854e-06, 1.8039e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11567303B2/embodiment-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

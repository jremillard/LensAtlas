"""US9482848B2/embodiment-5: miniature camera lens, 5 elements, 3.669 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.669 / 2
HALF_FIELD = 38.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.218494, None),  # 1: stop
    (1.56939, 0.733314, (1.535, 56.3)),
    (5.26564, 0.194923, None),
    (-2.86275, 0.2, (1.64, 23.8)),
    (-4.49636, 0.05, None),  # 5
    (2.5358, 0.268849, (1.64, 23.8)),
    (2.52989, 0.420648, None),
    (-7.02583, 0.65728, (1.565, 58)),
    (-0.97514, 0.241117, None),
    (-3.46232, 0.248958, (1.514, 56.8)),  # 10
    (1.3597, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.622022, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.493501, 1.82924e-01, -1.09512e-01, 8.05614e-03, 4.46936e-02, -1.53185e-02, -2.49485e-02),
    3: (20.866584, -8.75296e-02, -1.1967e-01, -4.6858e-02, 3.68546e-02, 7.49997e-02, -5.8086e-02),
    4: (-38.099012, -6.12999e-02, -7.19425e-03, -4.36947e-02, 2.98782e-02, 6.8003e-02, -4.19926e-02),
    5: (-35.490591, 4.79289e-02, 1.84519e-02, 4.06689e-02, -2.26558e-02, -7.24243e-02, 2.88184e-02),
    6: (-22.977698, -1.22478e-01, 2.18862e-02, -6.01753e-02, -1.16171e-03, 2.94108e-02, -8.99696e-03),
    7: (-13.717939, -9.56961e-02, -2.73039e-02, 2.774e-02, -1.12956e-02, -2.23347e-02, 4.38404e-02),
    8: (22.131655, 4.39987e-02, 1.26775e-02, -3.07891e-02, -3.26946e-03, 8.69795e-03, -1.13556e-03),
    9: (-4.194096, -9.30113e-03, 1.42308e-02, 8.114e-03, -8.78969e-05, -4.33889e-03, 7.55254e-04),
    10: (-50.0, -8.62473e-02, -2.47229e-02, 3.70766e-03, 4.7693e-03, 2.18187e-03, -2.03594e-03),
    11: (-11.209775, -8.52075e-02, 1.52465e-02, -2.33738e-03, -2.55997e-05, 4.66714e-05, -2.44408e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482848B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

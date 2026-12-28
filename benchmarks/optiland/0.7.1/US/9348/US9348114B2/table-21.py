"""US9348114B2/table-21: miniature camera lens, 6 elements, 3.41 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.41 / 1.6
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.44435, 0.641203, (1.565, 54.5)),  # 1
    (-2.7238, 0.05, None),
    (1.75077, 0.607991, (1.514, 56.8)),
    (1.8455, 0.18158, None),
    (INF, 0.513609, None),  # 5: stop
    (-18.2384, 0.3, (1.64, 23.3)),
    (8.26991, 0.204738, None),
    (-22.1908, 1.658505, (1.565, 58)),
    (-2.14953, 0.05, None),
    (16.04831, 1.13701, (1.565, 58)),  # 10
    (-1.15581, 0.130576, None),
    (7.96263, 0.329668, (1.607, 26.6)),
    (0.83186, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.383433, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-30.283821, 4.67123e-03, -4.90271e-04, 1.9718e-04, 1.25533e-05, 0.0, 0.0),
    2: (-11.036674, 5.03166e-04, 2.32672e-03, -5.63876e-04, 1.40065e-04, 0.0, 0.0),
    3: (0.080969, -3.93643e-02, 1.25249e-02, -4.20858e-03, 1.81054e-03, 0.0, 0.0),
    4: (-0.431337, -1.25856e-01, 7.29069e-02, -4.04386e-02, 9.12356e-03, 0.0, 0.0),
    6: (-50.0, -6.90487e-02, -2.0666e-02, 3.04592e-03, -1.037e-02, 0.0, 0.0),
    7: (26.569462, -6.01076e-03, -3.02137e-03, -5.26965e-04, -2.54771e-04, 0.0, 0.0),
    8: (35.086989, 1.02717e-02, 3.92766e-03, -1.4949e-03, -2.97257e-05, 0.0, 0.0),
    9: (-0.325961, -6.4839e-03, -3.86372e-04, -9.04322e-04, 1.68613e-04, 0.0, 0.0),
    10: (-37.032714, 1.09364e-02, 1.39802e-03, -8.05563e-04, 5.47966e-05, 2.29782e-05, -4.35436e-06),
    11: (-8.512798, 1.15922e-02, 1.03579e-04, 9.26978e-05, -7.19812e-05, -9.07611e-06, 7.82106e-07),
    12: (-50.0, -4.7147e-02, 5.6781e-03, 5.73099e-04, -1.21133e-04, -2.67642e-05, 9.04593e-07),
    13: (-4.901484, -2.80659e-02, 3.16122e-03, -2.56016e-04, -9.3635e-06, -7.92063e-06, 9.63749e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348114B2/table-21")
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

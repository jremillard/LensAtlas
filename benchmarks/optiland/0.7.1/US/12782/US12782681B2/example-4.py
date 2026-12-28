"""US12782681B2/example-4: wide-angle lens, 6 elements, 2.946 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.946 / 2.57
HALF_FIELD = 52.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.658, 0.5, (1.53504, 55.7)),  # 1
    (-30.836, 0.7, None),
    (INF, 0.13, None),  # 3: stop
    (-9.207, 0.69, (1.53504, 55.7)),
    (-1.993, 0.36, None),  # 5
    (7.4, 1.25, (1.53504, 55.7)),
    (-2.336, 0.29, None),
    (-0.914, 0.4, (1.6707, 19.3)),
    (-1.482, 0.1, None),
    (5.701, 0.78, (1.53504, 55.7)),  # 10
    (-5.993, 0.08, None),
    (2.111, 0.6, (1.6707, 19.3)),
    (1.244, 0.72, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.0, 5.61175e-02, -1.5038e-02, 2.88552e-03, -3.03416e-04, 1.31367e-05),
    2: (7.71923, 1.05704e-01, -3.69317e-03, 6.4934e-04, -2.28333e-03, 3.05181e-03),
    4: (0.0, -7.33122e-02, -3.56565e-02, -1.21429e-02, -5.18042e-02, 0.0),
    5: (0.0, -6.55551e-02, -2.51965e-02, 1.67314e-02, -2.80733e-02, 0.0),
    6: (0.0, -2.13289e-02, 6.16056e-03, -1.7139e-03, -9.21731e-04, 0.0),
    7: (0.0, -2.23579e-02, -4.14788e-03, 5.77057e-03, -1.59222e-03, 0.0),
    8: (-1.82227, -2.59014e-02, 3.24122e-02, -7.67586e-03, 8.03138e-04, 0.0),
    9: (-0.548902, 7.92887e-02, -7.05805e-03, 3.42842e-03, -2.61252e-04, 0.0),
    10: (3.72147, 2.82999e-02, -1.44233e-02, 1.08416e-03, -7.23917e-06, 0.0),
    11: (-7.25742, 1.19414e-01, -4.25677e-02, 6.8646e-03, -6.17852e-04, 2.34147e-05),
    12: (-0.837208, -6.6871e-02, 2.03052e-03, 8.55185e-04, -1.24435e-04, 4.782e-06),
    13: (-3.30201, -3.43016e-02, -4.2815e-03, -2.61852e-04, 7.9805e-06, -1.68955e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782681B2/example-4")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

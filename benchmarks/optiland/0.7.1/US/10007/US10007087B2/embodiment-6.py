"""US10007087B2/embodiment-6: miniature camera lens, 3 elements, 3.082 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.082 / 1.2
HALF_FIELD = 37.5014

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.451792631, 6.6, (1.661, 20.4)),  # 1
    (1.88578579, 0.72, None),
    (INF, 0.199, None),  # 3: stop
    (-4.815685, 1.97, (1.565, 58)),
    (-2.158486799, 0.05, None),  # 5
    (5.88301062, 3.617, (1.565, 58)),
    (-2.718111194, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 1.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.071376, 4.557584e-04, -1.007855e-06, -1.913423e-07, 7.463069e-09),
    2: (-3.009289, 7.982988e-02, 1.876881e-02, -1.760032e-02, 1.401816e-02),
    4: (-0.1656042, -1.933086e-02, -6.401879e-03, 2.776717e-03, -4.199053e-03),
    5: (0.2232099, -8.774677e-04, 1.097382e-03, -1.633159e-04, -2.868232e-06),
    6: (-18.46543, 7.97992e-03, -7.680794e-04, 4.469766e-05, -1.482013e-06),
    7: (-3.746334, -5.107393e-03, 1.146848e-03, -8.935869e-05, 2.06372e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007087B2/embodiment-6")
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

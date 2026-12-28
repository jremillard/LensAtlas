"""US12411309B2/embodiment-3: camera lens, 6 elements, 15.004 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 15.004 / 1.6
HALF_FIELD = 16.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -10.611, None),  # 1: stop
    (41.985, 4.0, (1.8017, 40.63)),
    (28.089, 5.621, None),
    (12.817, 2.282, (1.6204, 60.37)),
    (-32.853, 0.05, None),  # 5
    (9.888, 1.811, (1.6204, 60.37)),
    (200.0, 0.002, None),
    (200.0, 3.103, (1.7552, 27.55)),
    (5.776, 0.251, None),
    (6.55, 2.684, (1.7995, 42.25)),  # 10
    (9.891, 1.767, None),
    (-16.098, 4.0, (1.5806, 60.08)),
    (-480.0, 0.2, None),
    (INF, 0.4, (1.5233, 54.52)),
    (INF, 1.0, None),  # 15
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.129, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (8.2978, -2.1422e-04, -2.7935e-07, 2.1609e-08, -5.8891e-10, 1.4327e-11, -1.4697e-13, 5.8811e-16, -1.9919e-18, 0.0),
    3: (3.5679, -2.2265e-04, 1.0342e-06, 4.0963e-09, 8.8149e-10, -4.9414e-11, 1.4867e-12, -2.0991e-14, 9.792e-17, 1.7569e-19),
    12: (6.0394, -2.146e-03, 3.8383e-05, -2.1124e-05, 6.2143e-06, -1.3309e-06, 1.8574e-07, -1.5374e-08, 6.8542e-10, -1.28e-11),
    13: (42.268, -1.4614e-03, -6.0096e-05, 3.2606e-05, -7.0854e-06, 9.3256e-07, -7.4808e-08, 3.5748e-09, -9.2939e-11, 1.0034e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411309B2/embodiment-3")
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

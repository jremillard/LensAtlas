"""US9588319B2/embodiment-4: wide-angle lens, 5 elements, 3.16 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.16 / 1.8
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.08253, 0.342758, (1.565, 58)),  # 1
    (-47.62, -0.07089, None),
    (INF, 0.730701, None),  # 3: stop
    (-0.92931, 0.2, (1.65, 21.4)),
    (-1.02301, 0.050001, None),  # 5
    (5.94785, 1.791304, (1.565, 58)),
    (-1.98819, 0.639937, None),
    (-1.66652, 0.213679, (1.607, 26.6)),
    (-8.19577, 0.050306, None),
    (1.70235, 0.365536, (1.65, 21.4)),  # 10
    (1.59948, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.210677, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.470242, -3.33855e-02, 4.52792e-04, -3.48604e-02, 4.66502e-03, -1.08137e-03, -5.7106e-03),
    2: (49.108866, -3.16406e-02, -4.60281e-02, 6.7425e-03, -5.44651e-03, -9.11669e-03, 1.07261e-03),
    4: (-1.441745, -7.03643e-02, 2.28548e-02, 1.85668e-02, 5.11927e-02, 2.95662e-03, -3.07039e-02),
    5: (-1.78912, -8.58191e-02, 1.89588e-02, 5.95698e-02, 9.45137e-03, -9.1998e-03, -4.59178e-03),
    6: (-45.99312, -1.87133e-02, 8.87459e-03, -4.22299e-03, -1.13151e-03, 1.16751e-03, -1.83389e-04),
    7: (-0.729078, -3.88001e-02, 6.80803e-03, 1.61606e-03, -5.84649e-04, -2.361e-04, 6.24258e-05),
    8: (-0.294289, 2.5185e-03, 1.48499e-02, -7.14305e-04, -4.25187e-04, -5.10102e-05, 4.11624e-05),
    9: (-43.179444, 1.27953e-02, -1.14409e-03, -1.35844e-05, 6.45794e-06, 3.34295e-07, -6.7519e-08),
    10: (-26.08179, -1.01772e-02, 5.00146e-04, -6.4837e-05, 2.10761e-05, -1.81809e-06, 4.49934e-08),
    11: (-20.971524, -3.99499e-03, -3.31262e-04, 7.98168e-06, 2.76453e-06, -6.29397e-08, -1.68225e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588319B2/embodiment-4")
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

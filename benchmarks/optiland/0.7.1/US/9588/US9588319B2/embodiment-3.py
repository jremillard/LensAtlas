"""US9588319B2/embodiment-3: wide-angle lens, 5 elements, 3.158 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.158 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.04681, 0.344577, (1.565, 58)),  # 1
    (-54.5748, -0.07227, None),
    (INF, 0.731193, None),  # 3: stop
    (-0.93396, 0.2, (1.65, 21.4)),
    (-1.02779, 0.05, None),  # 5
    (5.88999, 1.790411, (1.565, 58)),
    (-1.99854, 0.638767, None),
    (-1.66649, 0.216342, (1.607, 26.6)),
    (-7.97137, 0.05, None),
    (1.70739, 0.3669, (1.65, 21.4)),  # 10
    (1.6043, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.207879, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.238904, -3.29715e-02, 1.82268e-03, -3.40162e-02, 4.29664e-03, -1.08137e-03, -5.7106e-03),
    2: (48.919619, -3.02938e-02, -4.53901e-02, 7.51133e-03, -3.87139e-03, -9.11669e-03, 1.07261e-03),
    4: (-1.4462, -6.98952e-02, 2.34209e-02, 1.94956e-02, 5.25804e-02, 2.95662e-03, -3.07039e-02),
    5: (-1.789056, -8.5735e-02, 1.91796e-02, 5.98743e-02, 9.80683e-03, -9.1998e-03, -4.59178e-03),
    6: (-45.823909, -1.87062e-02, 8.8774e-03, -4.2216e-03, -1.13097e-03, 1.16762e-03, -1.83435e-04),
    7: (-0.72791, -3.88224e-02, 6.7996e-03, 1.61456e-03, -5.84959e-04, -2.36175e-04, 6.24073e-05),
    8: (-0.294262, 2.66636e-03, 1.48594e-02, -7.14023e-04, -4.25278e-04, -5.10526e-05, 4.11471e-05),
    9: (-43.074695, 1.27939e-02, -1.1442e-03, -1.35964e-05, 6.45621e-06, 3.34011e-07, -6.75687e-08),
    10: (-26.084967, -1.01793e-02, 5.00008e-04, -6.48475e-05, 2.10752e-05, -1.81817e-06, 4.49871e-08),
    11: (-21.097793, -3.97075e-03, -3.30948e-04, 7.98974e-06, 2.76445e-06, -6.29752e-08, -1.68263e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588319B2/embodiment-3")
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

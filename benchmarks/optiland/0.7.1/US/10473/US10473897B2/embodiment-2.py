"""US10473897B2/embodiment-2: miniature camera lens, 7 elements, 3.796 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.796 / 2.3
HALF_FIELD = 38.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.04, None),  # 1: stop
    (45.918, 0.2, (1.6713, 19.24)),
    (16.35, 0.224, None),
    (2.749, 0.409, (1.5445, 55.99)),
    (-7.091, 0.03, None),  # 5
    (3.27, 0.2, (1.7174, 29.5)),
    (2.748, 0.551, None),
    (15.446, 0.487, (1.6713, 19.24)),
    (3.76, 0.111, None),
    (-11.606, 1.19, (1.5388, 56.07)),  # 10
    (-0.891, 0.02, None),
    (20.385, 0.2, (1.755, 51.16)),
    (4.056, 0.509, None),
    (5.186, 0.2, (1.5388, 56.07)),
    (0.986, 0.488, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.3335e-02, 5.853e-02, -4.1766e-02, 1.2591e-02, -5.4727e-02, 8.1201e-02, -3.4683e-02),
    3: (103.73, -7.1714e-02, 6.6726e-02, 4.8803e-02, -2.1938e-01, 8.8879e-02, 1.5806e-01, -1.2246e-01),
    4: (-12.712, 1.2311e-02, -2.8859e-02, -9.0768e-03, -9.5635e-02, -1.0126e-01, 2.0977e-01, -1.3412e-01),
    5: (-29.383, -6.2834e-02, -5.182e-02, 8.2911e-02, -2.0052e-01, 2.6789e-02, 1.4447e-01, -9.3281e-02),
    6: (0.0, -4.6594e-02, -5.3396e-02, 8.7318e-02, -5.8039e-02, -6.3384e-03, 7.1942e-02, -3.7008e-02),
    7: (0.0, -6.6949e-02, -5.2729e-02, 6.3589e-02, -2.1619e-02, -3.5322e-02, 4.4643e-02, -1.4001e-02),
    8: (-608.19, -1.1868e-01, -1.5187e-02, -2.2457e-02, 2.8332e-02, 1.87e-02, -2.778e-02, 7.1222e-03),
    9: (5.3086, -1.0495e-01, 2.4221e-03, 2.88e-03, 6.0483e-04, 1.7889e-03, -1.0545e-03, 9.6468e-05),
    10: (29.149, 2.2429e-03, 2.2034e-02, -8.7673e-03, 1.4783e-04, 1.0906e-03, 5.9885e-05, -1.7821e-04),
    11: (-3.3565, -6.5769e-02, 3.386e-02, -3.2446e-04, -3.5992e-04, -9.1775e-05, -2.8694e-05, 5.5194e-06),
    12: (96.876, -1.7221e-02, -2.3583e-03, -4.4873e-04, -2.5685e-04, 2.5184e-05, 1.0981e-05, 1.2199e-06),
    13: (-55.323, -1.6863e-02, -1.4419e-03, -1.577e-04, 1.1664e-05, 4.5242e-06, 1.0911e-06, 2.2626e-07),
    14: (-209.0, -2.9698e-02, 1.2125e-03, 2.2371e-04, 1.2449e-05, -8.2573e-07, -3.4741e-07, -6.6141e-08),
    15: (-6.6214, -2.7061e-02, 3.4723e-03, -3.4705e-04, 1.0077e-06, 1.0405e-06, 2.0722e-07, -3.0127e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10473897B2/embodiment-2")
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

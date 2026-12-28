"""US9557533B2/embodiment-3: wide-angle lens, 5 elements, 3.039 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.039 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.02803, 0.464828, (1.565, 54.5)),  # 1
    (4.44285, 0.123236, None),
    (INF, 0.186532, None),  # 3: stop
    (-18.5739, 0.423057, (1.565, 58)),
    (-3.36604, 0.207704, None),  # 5
    (-3.55383, 0.199999, (1.65, 21.4)),
    (-5.15647, 0.074405, None),
    (-3.08963, 1.688894, (1.565, 58)),
    (-1.07539, 0.049998, None),
    (1.94414, 0.635087, (1.607, 26.6)),  # 10
    (0.76796, 0.8, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.195104, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.347656, 1.91647e-04, 3.08261e-02, -3.97921e-02, 2.22305e-02, 5.60898e-03, -9.67948e-03),
    2: (0.12151, 1.32169e-02, -1.81899e-02, 1.99944e-02, -1.69557e-02, -1.64415e-02, 9.62832e-03),
    4: (26.679305, -7.04228e-02, 2.12716e-02, -1.30491e-01, 1.72171e-01, -1.48472e-01, 2.53247e-02),
    5: (6.792224, -6.30653e-02, 1.33734e-02, -2.82596e-02, -6.33444e-03, 2.28911e-02, -2.35985e-02),
    6: (4.146479, -1.16806e-01, 5.53498e-02, -8.99664e-02, -3.54104e-02, 7.45034e-02, -5.93876e-02),
    7: (-7.627328, -2.56619e-02, 1.01218e-02, -1.88653e-02, -3.92064e-03, 5.05208e-03, -1.04671e-04),
    8: (-20.405878, -3.13801e-02, -5.44548e-03, 9.57002e-03, 2.73762e-03, -2.28461e-03, 3.21241e-04),
    9: (-0.717901, 8.66306e-02, -2.07924e-02, 2.35401e-03, 7.74047e-05, 2.2812e-05, 5.488e-05),
    10: (-26.633811, -7.17233e-02, 1.66911e-02, -4.7221e-04, -1.82632e-03, 5.84228e-04, -5.89154e-05),
    11: (-4.272145, -4.5621e-02, 1.24389e-02, -2.09515e-03, 1.69218e-04, -5.1513e-06, -5.16437e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557533B2/embodiment-3")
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

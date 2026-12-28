"""US9625676B2/embodiment-3: wide-angle lens, 5 elements, 3.04 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.04 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.01439, 0.750426, (1.514, 56.8)),  # 1
    (2.0407, 3.602079, None),
    (INF, -0.41192, None),  # 3: stop
    (2.45222, 0.895428, (1.565, 58)),
    (6.7059, 0.560941, None),  # 5
    (16.39663, 0.932245, (1.565, 58)),
    (-6.07374, 0.656244, None),
    (4.42136, 1.816338, (1.565, 58)),
    (-2.38293, 0.404703, None),
    (-1.64664, 0.644876, (1.65, 21.4)),  # 10
    (23.53223, 0.1, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.340754, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.188212, 7.68638e-04, 4.63031e-04, 3.17897e-05, -1.7736e-05, 1.62062e-06, -4.91604e-08),
    2: (-1.927558, 3.07042e-02, -3.56515e-03, 2.06226e-03, -1.57112e-04, -4.694e-05, 7.39998e-06),
    4: (-6.483417, 5.43977e-02, -7.98057e-03, -3.53704e-04, 2.84484e-03, -1.02505e-03, 1.91368e-04),
    5: (17.661231, 7.24169e-03, -8.35956e-03, 1.30343e-02, -6.95135e-03, 1.36626e-03, 3.5883e-04),
    6: (-50.0, -2.98521e-02, -7.17571e-03, 4.28411e-03, -5.49235e-03, 1.23207e-03, -4.10727e-04),
    7: (-35.446479, -6.31537e-02, 6.03804e-03, 4.67416e-03, -8.03112e-03, 3.31979e-03, -5.3568e-04),
    8: (-31.675225, -1.90351e-03, -1.80684e-03, -1.67035e-03, 4.79102e-04, -5.59413e-05, 3.7044e-07),
    9: (-2.470764, -2.34691e-04, 2.48121e-03, -5.86228e-04, -1.95503e-04, 1.88094e-05, 1.13259e-06),
    10: (-1.570351, -4.25006e-04, -1.59178e-04, -3.75218e-05, -9.21011e-05, -1.1018e-05, 3.53632e-06),
    11: (49.288992, -4.6257e-03, -7.10887e-04, 3.42924e-05, 2.8873e-06, 3.68463e-07, -4.74132e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625676B2/embodiment-3")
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

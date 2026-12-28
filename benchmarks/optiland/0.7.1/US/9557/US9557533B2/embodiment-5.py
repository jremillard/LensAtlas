"""US9557533B2/embodiment-5: wide-angle lens, 5 elements, 3.093 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.093 / 2
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.96726, 0.348735, (1.565, 58)),  # 1
    (4.63529, 0.046245, None),
    (INF, 0.286974, None),  # 3: stop
    (-33.7622, 0.508366, (1.565, 58)),
    (-2.58414, 0.407255, None),  # 5
    (-0.89704, 0.340099, (1.65, 21.4)),
    (-1.09423, 0.05, None),
    (-7.6297, 0.948985, (1.565, 58)),
    (-1.4764, 0.50063, None),
    (-6.37848, 0.317812, (1.565, 54.5)),  # 10
    (1.86871, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.317202, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.799905, -5.86506e-02, 2.45141e-02, -1.94743e-01, 1.49974e-01, -1.70001e-02, -1.17111e-01),
    2: (9.508162, -2.01847e-02, -4.34688e-02, -1.23419e-01, 4.83008e-01, -9.35383e-01, 5.57579e-01),
    4: (50.0, -9.24282e-02, -8.33318e-02, 4.55566e-02, -4.76926e-01, 7.54173e-01, -7.68245e-01),
    5: (-22.549663, -2.50622e-01, 5.05485e-02, -8.11137e-02, -1.40739e-01, 2.5036e-01, -1.6644e-01),
    6: (-0.40798, 9.2407e-02, 8.37104e-03, 3.26026e-02, 3.72024e-02, -3.56015e-02, 4.03856e-02),
    7: (-1.078471, 7.45502e-02, -1.0242e-02, 9.62499e-03, 2.20977e-03, -9.68495e-03, 4.67709e-03),
    8: (-43.793037, -3.77545e-02, 1.09626e-02, -7.44444e-03, -6.9353e-04, 6.28811e-04, 2.25539e-05),
    9: (-0.432105, 2.01069e-02, 5.93556e-03, 1.89755e-03, 2.8435e-04, -1.66454e-04, 1.86947e-05),
    10: (-26.284287, -9.33066e-02, 2.72943e-02, -2.33288e-03, -2.21697e-04, 3.43707e-05, -3.78787e-06),
    11: (-6.508799, -3.82167e-02, 6.33388e-03, -5.30397e-04, 5.15219e-06, 1.61329e-06, -1.80627e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557533B2/embodiment-5")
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

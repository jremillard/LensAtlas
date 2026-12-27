"""US12681273B2/embodiment-6: wide-angle lens, 8 elements, 2.66 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 2.66 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.7391, 1.249, (1.772, 49.6)),  # 1
    (2.0552, 0.931, None),
    (21.6584, 0.5, (1.671, 19.5)),
    (20.6384, 0.348, None),
    (INF, 0.077, None),  # 5
    (-5.1391, 1.112, (1.614, 25.7)),
    (-4.2555, 0.878, None),
    (INF, 0.101, None),  # 8: stop
    (-13.5165, 1.33, (1.693, 53.2)),
    (-3.2349, 0.673, None),  # 10
    (INF, 0.0, None),
    (5.2873, 2.123, (1.545, 56)),
    (-2.0243, 0.031, (1.485, 53.2)),
    (-2.0468, 0.5, (1.671, 19.5)),
    (-12.6155, 1.477, None),  # 15
    (8.5809, 1.25, (1.545, 56)),
    (9.7934, 0.1, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.186, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (48.9456, 5.10574e-02, -2.054774e-05, -1.724157e-02, 1.611481e-02, -8.573664e-03, 2.172241e-03, -2.038968e-04),
    4: (35.0097, 8.557804e-02, -5.20861e-04, -1.805787e-02, 2.284483e-02, -1.440578e-02, 2.946634e-03, 1.385266e-05),
    6: (-1.33324, 4.783552e-02, -1.580102e-02, 2.475774e-02, -2.451843e-02, 1.696597e-02, -7.06923e-03, 1.217285e-03),
    7: (0.704642, 2.929627e-02, -5.266842e-03, 4.992716e-03, -2.630648e-03, 5.662343e-04, 2.080446e-05, -5.054052e-06),
    9: (77.716, 1.377387e-02, -4.637716e-03, 3.113105e-04, 1.024359e-05, -1.783204e-18, 0.0, 0.0),
    10: (0.392345, -1.110295e-03, -1.568067e-03, -2.389469e-04, 1.483542e-04, -4.850254e-05, 0.0, 0.0),
    12: (-6.68159, 1.340618e-03, -9.347566e-04, -2.51019e-04, 4.034027e-04, -1.76878e-04, 3.965157e-05, -3.892958e-06),
    13: (-0.530768, 1.231687e-01, -2.81273e-01, 3.131491e-01, -1.935014e-01, 6.737577e-02, -1.232865e-02, 9.204525e-04),
    14: (-0.425817, 4.666722e-02, -9.403574e-02, 1.072851e-01, -6.677982e-02, 2.313137e-02, -4.197472e-03, 3.119909e-04),
    15: (-65.6531, -7.841978e-03, 2.594508e-03, -6.675814e-04, 7.023099e-05, 5.090968e-06, -7.285429e-07, 1.445342e-08),
    16: (-90.0, -6.052548e-03, -6.894282e-03, 2.67819e-03, -6.795675e-04, 1.07242e-04, -8.463607e-06, 2.455272e-07),
    17: (-19.0038, -1.07138e-02, -5.363944e-04, 1.196022e-04, -1.788869e-05, 9.656823e-07, 1.305735e-07, -1.199003e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12681273B2/embodiment-6")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

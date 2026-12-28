"""US10739564B2/table-2: miniature camera lens, 5 elements, 3.354 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.354 / 1.8
HALF_FIELD = 40.695

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.376, None),  # 1: stop
    (1.228, 0.573, (1.5441, 56.12)),
    (4.609, 0.078, None),
    (157.569, 0.201, (1.6614, 20.41)),
    (6.255, 0.377, None),  # 5
    (-6.05, 0.258, (2.024, 20.41)),
    (-8.049, 0.32, None),
    (-5.977, 0.581, (1.5441, 56.12)),
    (-0.962, 0.313, None),
    (-2.624, 0.295, (1.5352, 56.12)),  # 10
    (1.522, 0.329, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.469, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.022715, -1.4757e-02, 1.1203e-01, -4.4188e-01, 1.0203e+00, -1.4794e+00, 1.2352e+00, -5.0464e-01),
    3: (-57.623, 8.79e-03, -3.381e-01, 1.4926e+00, -3.9812e+00, 6.2918e+00, -5.3641e+00, 1.8304e+00),
    4: (-7.8407, -4.7472e-02, 1.8389e-01, 3.8677e-02, -2.2352e-01, 2.0831e-01, 5.8972e-02, -1.1034e-01),
    5: (38.51, -4.9444e-02, 1.319e+00, -7.6279e+00, 2.9276e+01, -6.4191e+01, 7.5351e+01, -3.6835e+01),
    6: (57.425, -2.3239e-01, 5.6298e-01, -4.0021e+00, 1.6503e+01, -3.8501e+01, 4.7671e+01, -2.4281e+01),
    7: (-3.7517, -1.7318e-01, -3.7778e-02, 3.786e-01, -1.1212e+00, 1.5877e+00, -9.7466e-01, 1.7741e-01),
    8: (-7.6776, -7.6583e-02, 1.1822e-01, -1.845e-01, 1.8399e-01, -9.1175e-02, 2.1364e-02, -1.8989e-03),
    9: (-1.0029, 2.5149e-01, -2.526e-01, 2.4027e-01, -1.3001e-01, 4.087e-02, -7.1651e-03, 5.4142e-04),
    10: (-14.985, -9.2344e-02, 3.8552e-02, -6.5874e-03, 1.0395e-03, -2.207e-04, 3.1058e-05, -1.7088e-06),
    11: (-13.453, -8.7717e-02, 4.3906e-02, -1.9056e-02, 5.2653e-03, -9.0575e-04, 8.7475e-05, -3.4368e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10739564B2/table-2")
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

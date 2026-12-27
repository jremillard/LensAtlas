"""US11803037B2/embodiment-3: wide-angle lens, 5 elements, 2.751 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.751 / 2.08
HALF_FIELD = 47.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.113, None),  # 1: stop
    (1.487, 0.374, (1.5444, 55.82)),
    (3.731, 0.478, None),
    (12.888, 0.294, (1.6613, 20.37)),
    (3.845, 0.08, None),  # 5
    (-13.864, 0.735, (1.6074, 56.65)),
    (-2.226, 0.366, None),
    (3.55, 0.465, (1.6359, 23.82)),
    (3.925, 0.06, None),
    (1.219, 0.3, (1.6153, 25.94)),  # 10
    (1.102, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.32, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.8615, -5.068e-02, -4.0454e-02, -1.2324e-01, -6.9745e-01, 7.5625e+00, -3.321e+01, 7.3427e+01, -8.2627e+01, 3.6529e+01),
    3: (12.737, -3.8839e-02, 1.4519e-01, -1.8107e+00, 9.5442e+00, -3.1175e+01, 5.9409e+01, -6.3844e+01, 3.3452e+01, -6.3684e+00),
    4: (-11.614, -2.981e-01, 1.5538e-01, 6.5753e-01, -7.6221e+00, 1.993e+01, -1.7891e+01, -1.9989e+01, 5.207e+01, -2.9995e+01),
    5: (-24.697, -1.2439e-01, -6.3306e-01, 3.4434e+00, -9.7797e+00, 1.6876e+01, -1.8825e+01, 1.345e+01, -5.6265e+00, 1.0551e+00),
    6: (89.829, 9.8638e-02, -1.3863e+00, 4.9253e+00, -1.0061e+01, 1.3243e+01, -1.1153e+01, 5.7693e+00, -1.6675e+00, 2.0634e-01),
    7: (0.91337, 1.0486e-01, -6.4237e-01, 6.8412e-01, 3.5725e-01, -1.7624e+00, 2.0713e+00, -1.1903e+00, 3.4006e-01, -3.8463e-02),
    8: (1.906, 3.0174e-01, -7.431e-01, 7.3988e-01, -4.9849e-01, 1.3963e-01, 7.1512e-02, -7.7689e-02, 2.5366e-02, -2.8886e-03),
    9: (2.5931, 1.6674e-01, -1.6957e-01, -4.1707e-02, 9.1106e-02, -5.9306e-02, 2.4312e-02, -6.1214e-03, 8.4053e-04, -4.7989e-05),
    10: (-1.5447, -2.2784e-01, -1.9859e-02, 2.6064e-04, 3.5071e-02, -2.0556e-02, 5.424e-03, -7.7023e-04, 5.749e-05, -1.7794e-06),
    11: (-1.9201, 1.0943e-02, -3.5292e-01, 3.2861e-01, -1.4717e-01, 3.8175e-02, -6.026e-03, 5.7158e-04, -2.9943e-05, 6.648e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11803037B2/embodiment-3")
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

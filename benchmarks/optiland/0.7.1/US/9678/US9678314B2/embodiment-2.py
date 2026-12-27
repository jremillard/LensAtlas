"""US9678314B2/embodiment-2: miniature camera lens, 6 elements, 3.359 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.359 / 2
HALF_FIELD = 40.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3, None),  # 1: stop
    (1.28433, 0.511, (1.5441, 56.12)),
    (18.01969, 0.03, None),
    (5.94017, 0.181, (1.651, 21.51)),
    (2.17418, 0.326, None),  # 5
    (-3.82868, 0.182, (1.651, 21.51)),
    (-4.76282, 0.036, None),
    (7.23882, 0.291, (1.5441, 56.12)),
    (16.0242, 0.376, None),
    (-4.08992, 0.416, (1.5352, 56.12)),  # 10
    (-1.04107, 0.4, None),
    (-2.23731, 0.266, (1.5352, 56.12)),
    (2.07908, 0.4, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.312, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.28974, 1.7986e-02, 3.4951e-02, -3.291e-02, 1.2056e-03, 5.543e-02, 6.5125e-02, -1.543e-01),
    3: (0.0, 2.2751e-02, -4.9566e-03, 5.6609e-02, 3.4404e-03, -1.0046e-01, -1.6315e-01, 3.0269e-02),
    4: (24.53, -1.808e-02, 6.076e-02, 4.9547e-02, -6.6202e-02, 2.4742e-02, 2.5026e-02, -3.2894e-01),
    5: (0.036699, 1.4443e-02, 2.5597e-02, 1.3377e-01, 8.3e-02, -1.5322e-01, -2.1021e-01, 1.1049e+00),
    6: (17.824, -1.887e-02, -1.207e-01, -3.7131e-02, 1.2489e-01, 2.6992e-01, 3.0741e-01, 8.1138e-01),
    7: (24.347, -5.3974e-03, -9.2917e-02, 6.4341e-03, 1.2526e-01, 1.6586e-01, 1.3179e-01, 8.4201e-02),
    8: (0.0, -1.3764e-01, 3.0359e-02, 2.4666e-02, 1.2086e-02, 2.0051e-02, 2.04e-02, -4.5081e-02),
    9: (0.0, -1.2636e-01, -7.5127e-03, 1.4815e-02, 9.3526e-03, 8.2713e-03, 2.9775e-03, -5.6693e-03),
    10: (6.7624, -5.2562e-02, -2.8823e-02, 5.5728e-03, -1.929e-02, -2.6618e-03, 4.4693e-03, 4.6817e-03),
    11: (-3.4089, -8.3429e-02, 4.7619e-02, -2.5611e-03, 1.8981e-04, -1.2638e-03, -2.5281e-04, 2.4732e-04),
    12: (-0.14203, -5.1155e-04, 1.1539e-02, 3.5187e-04, -1.8272e-04, -2.0032e-05, 3.5976e-07, 9.4814e-07),
    13: (-23.327, -5.9953e-02, 1.3585e-02, -3.3726e-03, 2.3138e-04, 1.3514e-05, 7.4231e-07, 1.3426e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9678314B2/embodiment-2")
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

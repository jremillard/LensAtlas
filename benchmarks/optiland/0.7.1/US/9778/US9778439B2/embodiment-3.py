"""US9778439B2/embodiment-3: miniature camera lens, 3 elements, 2.43 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 3000.0
STOP = 1
EPD = 2.43 / 2.2
HALF_FIELD = 42.879

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01903, None),  # 1: stop
    (1.77438, 0.78199, (1.544, 56.09)),
    (-2.11103, 0.34773, None),
    (-0.45618, 0.23565, (1.642, 22.46)),
    (-0.67549, 0.025, None),  # 5
    (1.77149, 0.99826, (1.544, 56.09)),
    (2.48171, 0.13043, None),
    (INF, 0.22, (1.517, 64.13)),
    (INF, 0.67996, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.9100856, -1.801374e-01, 6.376915e-01, -6.576845e+00, 2.242705e+01, -4.461228e+00, -2.285404e+02, 7.124592e+02, -8.317305e+02, 2.728246e+02),
    3: (-49.63694, -1.038543e+00, 3.667163e+00, -1.944603e+01, 7.113422e+01, -1.464612e+02, 1.538951e+02, -6.522862e+01, 2.832625e-01, -1.543681e-01),
    4: (-3.251183, -1.873186e+00, 8.095096e+00, -8.99921e+00, -1.274942e+01, 6.328323e+01, -1.229436e+02, 1.378258e+02, -7.898571e+01, 1.5468e+01),
    5: (-2.830111, -9.295677e-01, 5.651559e+00, -1.621204e+01, 4.456285e+01, -8.398777e+01, 8.961851e+01, -4.881738e+01, 1.18549e+01, -1.633535e+00),
    6: (-61.99993, -1.044794e-01, 6.230933e-01, -3.754133e+00, 1.108071e+01, -1.962419e+01, 2.121992e+01, -1.334207e+01, 4.23814e+00, -4.546224e-01),
    7: (-4.519939, -1.980745e-01, 2.466331e-01, -2.752862e-01, 1.967775e-01, -8.753474e-02, 2.241757e-02, -2.946172e-03, 1.844096e-04, -1.40748e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9778439B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

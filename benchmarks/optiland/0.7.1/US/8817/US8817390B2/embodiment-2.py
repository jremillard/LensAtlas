"""US8817390B2/embodiment-2: miniature camera lens, 4 elements, 2.113 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.113 / 2.41
HALF_FIELD = 37.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (1.53, 0.583, (1.534622, 56.1603)),
    (-1.4053, 0.269, None),
    (-0.5542, 0.27, (1.635489, 23.9114)),
    (-1.1767, 0.0483, None),  # 5
    (-6.3097, 0.5193, (1.534622, 56.1603)),
    (-0.4766, 0.02, None),
    (-99.0084, 0.3, (1.534622, 56.1603)),
    (0.524492, 0.28, None),
    (INF, 0.3, (1.514798, 54.1983)),  # 10
    (INF, 0.4272, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.26e-01, -8.538e-01, 2.592e+00, -1.406e+01, 0.0, 0.0, 0.0),
    3: (-21.8, -1.305e+00, 1.51e+00, -1.029e+00, -3.746e+00, 1.447e+00, 0.0, 0.0),
    4: (-0.34, 7.278e-01, -2.477e+00, 3.497e+01, -1.082e+02, 1.227e+02, 0.0, 0.0),
    5: (-2.2, 3.08e-02, 2.405e+00, -1.258e+01, 4.436e+01, -7.945e+01, 5.302e+01, 0.0),
    6: (0.0, -1.316e-01, 2.076e+00, -1.012e+01, 2.337e+01, -2.433e+01, 7.624e+00, 0.0),
    7: (-4.58, -5.276e-01, 2.673e+00, -7.614e+00, 1.217e+01, -7.864e+00, 3.477e-01, 9.708e-01),
    8: (0.0, -9.07e-02, -6.649e-01, 1.076e+00, -6.227e-01, 1.214e-01, 0.0, 0.0),
    9: (-6.9, -4.632e-01, 9.046e-01, -1.792e+00, 2.298e+00, -1.758e+00, 7.23e-01, -1.242e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817390B2/embodiment-2")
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

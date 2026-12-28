"""US9411131B2/embodiment-6: miniature camera lens, 6 elements, 3.408 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.408 / 2.4
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.029668, None),  # 1: stop
    (2.8954, 0.52156, (1.565, 58)),
    (-7.24759, 0.689145, None),
    (-1.48413, 0.23, (1.607, 26.6)),
    (-3.41132, 0.239872, None),  # 5
    (6.30964, 0.965044, (1.565, 54.5)),
    (-2.32431, 0.05, None),
    (19.2363, 0.282111, (1.64, 23.3)),
    (-5.58426, 0.05, None),
    (528.1766, 0.3, (1.583, 30.2)),  # 10
    (1.82622, 0.324626, None),
    (1.19176, 0.472858, (1.583, 30.2)),
    (0.9967, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.225151, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.690012, 1.05589e-02, -5.72757e-02, 1.84626e-02, -7.73362e-02, 0.0, 0.0),
    3: (36.32293, -5.2212e-02, -4.86417e-02, 9.52386e-03, -4.64593e-02, 0.0, 0.0),
    4: (-0.650766, -5.0278e-02, -2.62871e-02, -1.47042e-02, 1.17599e-02, 0.0, 0.0),
    5: (5.727585, -3.71271e-02, 3.65516e-03, 7.38554e-03, 2.32848e-03, 0.0, 0.0),
    6: (-44.749031, -1.30476e-02, -5.12597e-03, 2.06184e-03, -1.35137e-03, 0.0, 0.0),
    7: (0.228574, 3.44159e-03, -4.60924e-03, -7.50965e-04, -2.32002e-04, 0.0, 0.0),
    8: (18.842408, -4.20777e-02, -7.37499e-03, -2.16379e-03, -6.58047e-04, 0.0, 0.0),
    9: (9.116297, 4.03037e-02, -9.53185e-03, 5.21507e-04, 5.64967e-04, -1.36856e-04, -5.7592e-05),
    10: (-50.0, -4.14358e-03, -7.07317e-04, 5.58814e-04, -3.57723e-05, 0.0, 0.0),
    11: (-7.083912, -3.5061e-02, -5.62341e-03, 1.62949e-03, 5.756e-05, -2.07819e-04, 3.27006e-05),
    12: (-2.733238, -1.35902e-01, -3.38444e-03, 3.81361e-03, 1.07507e-03, -1.30084e-04, -2.22776e-05),
    13: (-2.183834, -1.38907e-01, 3.8416e-02, -6.91706e-03, -2.14617e-04, 2.9423e-04, -2.99856e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411131B2/embodiment-6")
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

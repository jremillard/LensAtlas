"""US8934180B2/embodiment-7: miniature camera lens, 5 elements, 2.16 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.16 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.022, None),  # 1: stop
    (1.46, 0.35, (1.544, 55.9)),
    (-3.284, 0.169, None),
    (-2.145, 0.365, (1.544, 55.9)),
    (-1.233, 0.084, None),  # 5
    (-0.862, 0.354, (1.64, 23.3)),
    (-2.525, 0.089, None),
    (-1.761, 0.234, (1.544, 55.9)),
    (-1.543, 0.03, None),
    (0.832, 0.599, (1.544, 55.9)),  # 10
    (0.697, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.15, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.0148, 9.4745e-02, -1.0377e+00, 1.5695e+00, -1.532e+01, 1.1215e+00, -5.0663e+00, 0.0),
    3: (-50.0, -5.5064e-01, -1.1857e+00, 1.6404e+00, -8.592e+00, -9.7985e+00, 9.5226e+00, 0.0),
    4: (-13.882, -4.9913e-01, 3.0202e-01, -1.1353e+01, 4.4082e+01, -1.152e+02, 1.0647e+02, 0.0),
    5: (-12.724, -1.2374e+00, 4.7879e-01, -9.2022e-01, 3.3198e+00, -4.7939e-01, -8.3765e+00, 0.0),
    6: (-1.1761, -1.3413e+00, 2.6204e+00, -1.5028e+00, 9.6737e+00, -2.3962e+01, 1.7381e+01, 0.0),
    7: (-5.5874, -8.6927e-01, 1.5257e+00, -3.1413e-01, -6.954e-01, 7.7291e-01, 3.94e-02, 0.0),
    8: (-50.0, 1.5795e+00, -5.6449e+00, 1.2788e+01, -2.0501e+01, 1.8404e+01, -6.9367e+00, 0.0),
    9: (-0.78824, 1.5796e+00, -2.2189e+00, 8.9487e-01, 6.0618e-01, -7.4746e-01, 2.8554e-01, -5.1438e-02),
    10: (-2.8042, -9.0088e-01, 1.4353e+00, -1.5399e+00, 1.0396e+00, -3.995e-01, 8.1205e-02, -9.9984e-03),
    11: (-3.7464, -3.5209e-01, 4.2447e-01, -3.8755e-01, 2.1815e-01, -7.1642e-02, 1.2328e-02, -8.56e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8934180B2/embodiment-7")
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

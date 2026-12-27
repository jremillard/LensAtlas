"""US8982483B2/embodiment-6: miniature camera lens, 4 elements, 4.36 mm, f/2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.36 / 2.74

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.64405, 0.653, (1.544, 55.9)),  # 1
    (13.4771, 0.035, None),
    (INF, 0.226, None),  # 3: stop
    (-3.0026, 0.513, (1.633, 23.4)),
    (-7.9576, 1.102, None),  # 5
    (10.9409, 0.759, (1.544, 55.9)),
    (-2.07536, 0.532, None),
    (-1.12575, 0.35, (1.53, 55.8)),
    (-5.6721, 0.6, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.188, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.397882, 3.23448e-02, -1.74693e-02, 4.61583e-02, 2.36955e-02, -5.27921e-02),
    2: (14.2328, 3.37887e-03, -4.94509e-02, 5.12269e-02, -1.02771e-01, -1.41578e-03),
    4: (11.8257, -1.89157e-03, 1.65693e-01, -3.87712e-01, 4.08921e-01, -5.17754e-04),
    5: (45.5832, 2.76627e-02, -4.40089e-03, 2.64364e-02, -8.1232e-03, 7.68124e-03),
    6: (18.2423, -7.07037e-02, 3.89685e-03, -3.22849e-03, 1.12245e-04, -5.00956e-04),
    7: (0.297683, -4.106e-02, -1.83585e-03, 2.1235e-02, -6.53066e-03, 7.868e-04),
    8: (-1.08037, 1.22857e-02, 1.84041e-02, 3.28635e-03, -2.34833e-03, 2.34242e-04),
    9: (2.46004, 5.28734e-02, -1.76464e-02, 1.15583e-03, 2.85897e-04, -3.96548e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8982483B2/embodiment-6")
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

"""US9223114B2/embodiment-7: miniature camera lens, 5 elements, 2.61 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.61 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.707, 0.248, (1.571, 50.9)),  # 1
    (2.352, 0.048, None),
    (INF, 0.13, None),  # 3: stop
    (3.273, 0.255, (1.565, 56)),
    (3.827, 0.08, None),  # 5
    (1.786, 0.403, (1.544, 55.9)),
    (5.769, 0.366, None),
    (-1.066, 0.521, (1.565, 56)),
    (-0.628, 0.03, None),
    (248.402, 0.763, (1.639, 23.5)),  # 10
    (1.235, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.3248, -7.7878e-02, 2.0718e+00, -1.7348e+01, 6.3632e+01, -1.1853e+02, 8.5537e+01, 0.0),
    2: (1.5764, -2.025e-01, -2.1325e-01, -3.3288e+00, 1.4222e+01, -3.2498e+01, 2.8334e+01, 0.0),
    4: (-21.795, -2.0476e-01, -4.6244e-01, 4.4066e+00, -2.273e+01, 4.8561e+01, -3.4926e+01, 0.0),
    5: (-30.0, -9.1685e-01, -1.615e+00, 2.7604e+01, -1.4099e+02, 3.8856e+02, -5.3039e+02, 2.7821e+02),
    6: (-26.918, -7.4859e-01, 6.5438e-01, -3.7648e+00, 1.511e+01, -1.5643e+01, 8.3934e-01, -9.7461e-02),
    7: (5.0, -1.5093e-01, -4.7322e-01, 1.8728e+00, -3.4282e+00, 4.6492e+00, -3.9994e+00, 1.1896e+00),
    8: (-1.1847, 6.5398e-03, -4.8656e-01, 2.554e+00, -3.23e+00, 1.4231e+00, 2.8687e-01, -4.6771e-01),
    9: (-1.1714, 3.1766e-01, -1.2589e+00, 2.9398e+00, -4.2477e+00, 4.3324e+00, -2.5704e+00, 6.1751e-01),
    10: (5.0, -1.0289e-01, 1.0767e-02, -4.1496e-02, 3.3395e-02, -2.154e-02, -5.2949e-04, 1.8227e-04),
    11: (-12.256, -8.658e-02, 3.472e-02, -1.439e-02, 3.2901e-03, -2.3604e-04, -8.3973e-05, 1.7216e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9223114B2/embodiment-7")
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

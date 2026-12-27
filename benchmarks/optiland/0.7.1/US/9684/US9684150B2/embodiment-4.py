"""US9684150B2/embodiment-4: miniature camera lens, 5 elements, 2.214 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.214 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.319856157, 0.392, (1.535, 56.07)),
    (97.27161829, 0.056, None),
    (INF, 0.0, None),
    (2.08181587, 0.182, (1.642, 22.46)),  # 5
    (1.084738902, 0.169, None),
    (2.148374593, 0.272, (1.535, 56.07)),
    (5.207834769, 0.245, None),
    (-1.727207623, 0.362, (1.535, 56.07)),
    (-0.512074191, 0.03, None),  # 10
    (2.756895155, 0.325, (1.544, 55.53)),
    (0.526918867, 0.184, None),
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.548, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-8.873074, 4.182642e-01, -9.007302e-01, 6.562469e-01, 4.776581e+00, -3.194586e+01, 8.94278e+01, -1.336829e+02, 3.643671e+01, 8.184834e+01),
    3: (1128.56, -9.955889e-01, 5.524404e+00, -1.242678e+01, -3.665508e+01, 2.557769e+02, -5.249939e+02, 3.812455e+02, 0.0, 0.0),
    5: (-80.69214, -7.861613e-01, 4.416204e+00, -5.660714e+00, -5.05444e+01, 2.313746e+02, -3.87761e+02, 2.311124e+02, 0.0, 0.0),
    6: (-13.66661, -1.720934e-01, 2.068884e+00, -5.926265e+00, 7.743336e+00, -2.018253e+01, 6.045431e+01, -6.836498e+01, 0.0, 0.0),
    7: (-54.242, -6.057671e-03, 0.0, -4.244115e+00, 5.237343e+01, -1.971893e+02, 3.568213e+02, -2.503223e+02, 0.0, 0.0),
    8: (-208.6725, -5.020523e-02, -4.314041e-01, -3.323453e+00, 1.830206e+01, -5.286698e+01, 7.459554e+01, -3.279505e+01, 0.0, 0.0),
    9: (1.192571, 5.768865e-01, -4.904417e+00, 4.104439e+01, -2.256471e+02, 7.981593e+02, -1.803021e+03, 2.480124e+03, -1.87196e+03, 5.884371e+02),
    10: (-3.402716, -2.509288e-01, -1.125075e+00, 1.038892e+01, -3.84438e+01, 9.043555e+01, -1.271533e+02, 1.002431e+02, -4.026377e+01, 6.23929e+00),
    11: (-27.32118, -7.455428e-01, 1.401397e+00, -2.896999e+00, 4.807534e+00, -5.028832e+00, 3.246259e+00, -1.26809e+00, 2.758064e-01, -2.566111e-02),
    12: (-5.754112, -5.035431e-01, 8.546452e-01, -1.311207e+00, 1.453903e+00, -1.125726e+00, 5.894328e-01, -1.983446e-01, 3.846234e-02, -3.218634e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9684150B2/embodiment-4")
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

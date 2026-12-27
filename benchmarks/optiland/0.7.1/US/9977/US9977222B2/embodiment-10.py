"""US9977222B2/embodiment-10: miniature camera lens, 6 elements, 4.3 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.3 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.343, None),  # 1: stop
    (1.624, 0.661, (1.544, 56)),
    (-83.186, 0.053, None),
    (15.401, 0.23, (1.614, 25.6)),
    (2.522, 0.305, None),  # 5
    (INF, 0.007, None),
    (7.548, 0.457, (1.544, 56)),
    (-40.393, 0.265, None),
    (-5.052, 0.414, (1.66, 20.4)),
    (-6.134, 0.235, None),  # 10
    (2.99, 0.34, (1.544, 56)),
    (2.764, 0.323, None),
    (2.717, 0.681, (1.544, 56)),
    (1.693, 0.524, None),
    (INF, 0.22, (1.517, 64.2)),  # 15
    (INF, 0.286, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.46583, 8.5233e-03, -2.295e-03, 4.1493e-02, -1.1495e-01, 1.1618e-01, -4.9259e-02, 0.0),
    3: (-1.0, -1.4856e-01, 5.1981e-01, -9.5366e-01, 9.7608e-01, -5.55e-01, 1.2721e-01, 0.0),
    4: (-90.0, -2.628e-01, 9.4527e-01, -1.8143e+00, 2.1123e+00, -1.3356e+00, 3.4672e-01, 0.0),
    5: (-2.3592, -1.4985e-01, 5.1956e-01, -9.3157e-01, 1.0582e+00, -5.3906e-01, 9.0869e-02, 0.0),
    7: (-1.0, -9.8082e-02, 4.5968e-03, 7.6452e-02, -3.2595e-01, 5.3929e-01, -2.3598e-01, 0.0),
    8: (0.0, -8.9292e-02, 3.2295e-02, -1.0241e-01, 9.5789e-02, -2.306e-02, 6.868e-02, -3.7622e-02),
    9: (6.1213, -5.4533e-02, 2.3744e-02, -3.3179e-02, -3.401e-02, 1.017e-01, -4.5073e-02, 0.0),
    10: (-6.664, -3.2569e-02, -9.0012e-02, 1.7899e-01, -1.6933e-01, 1.0358e-01, -3.5257e-02, 4.684e-03),
    11: (1.4688, 4.1527e-02, -2.383e-01, 2.1163e-01, -1.2947e-01, 5.1071e-02, -1.1495e-02, 1.1172e-03),
    12: (-1.929, 3.4671e-02, -1.0344e-01, 6.5663e-02, -2.262e-02, 4.6365e-03, -5.4963e-04, 2.9446e-05),
    13: (-1.8191, -2.4032e-01, 1.0316e-01, -1.1881e-02, -3.8765e-03, 1.388e-03, -1.5922e-04, 6.3369e-06),
    14: (-0.82945, -2.2769e-01, 1.0577e-01, -4.1114e-02, 1.1224e-02, -1.9791e-03, 1.9668e-04, -8.17e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977222B2/embodiment-10")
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

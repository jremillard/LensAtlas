"""US12717117B2/embodiment-2: miniature camera lens, 6 elements, 3.38 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.38 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.3333, 0.2, (1.545, 56.1)),  # 1
    (1.5457, 0.771, None),
    (INF, 0.026, None),  # 3: stop
    (9.0909, 0.593, (1.544, 56)),
    (-2.4875, 0.1, None),  # 5
    (INF, 4.2, (1.803, 46.8)),
    (INF, 0.5, None),
    (5.8904, 0.26, (1.686, 18.4)),
    (2.3443, 0.03, None),
    (2.3817, 1.393, (1.544, 56)),  # 10
    (9.5238, 0.1, None),
    (INF, 0.992, None),
    (3.2436, 1.8, (1.544, 56)),
    (-3.043, 0.16, None),
    (1.5746, 0.482, (1.686, 18.4)),  # 15
    (0.9725, 0.957, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.201, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-90.0, -6.6228593e-02, 6.660303e-02, -9.3475454e-02, 9.8817744e-02, -6.9380249e-02, 2.8150595e-02, -4.9336209e-03, 0.0, 0.0, 0.0, 0.0),
    2: (-6.3976, 1.2651691e-01, -8.0597327e-02, 1.8113552e-02, 9.8102967e-02, -1.7110685e-01, 1.308486e-01, -3.8360603e-02, 0.0, 0.0, 0.0, 0.0),
    4: (37.0953, -1.9039611e-03, -1.659535e-03, -3.330226e-03, 2.1667379e-02, -4.9906122e-02, 5.6363118e-02, -2.2858352e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-0.761654, -1.7067005e-02, 1.2440428e-02, -4.6873122e-02, 8.9855546e-02, -1.0231636e-01, 6.4202772e-02, -1.6084886e-02, 0.0, 0.0, 0.0, 0.0),
    8: (-27.603, -6.2593476e-02, 1.2700725e-01, -1.2168303e-01, 6.6047049e-02, -2.0032438e-02, 1.78652e-03, 1.0847965e-03, -4.9366001e-04, 9.6153848e-05, -9.5383318e-06, 3.9205515e-07),
    9: (-7.17426, -8.524706e-02, 1.7002233e-01, -1.6445842e-01, 9.8917369e-02, -3.9729754e-02, 1.083157e-02, -1.9800636e-03, 2.324136e-04, -1.5837645e-05, 4.7647075e-07, 0.0),
    10: (-9.77197, 1.149874e-02, -7.8184184e-04, -1.3267935e-02, 1.5020615e-02, -8.0272904e-03, 2.5056533e-03, -4.8384285e-04, 5.7276652e-05, -3.8283814e-06, 1.1106928e-07, 0.0),
    11: (-90.0, 3.4473282e-02, -5.6715852e-02, 2.9527151e-02, -9.2406806e-03, 1.8487963e-03, -2.2222492e-04, 1.2261558e-05, 1.5210025e-07, -3.4027586e-08, 0.0, 0.0),
    13: (-9.06815, 5.8640775e-02, -2.8348061e-02, 1.11321e-02, -3.847313e-03, 9.5001095e-04, -1.5021748e-04, 1.4496648e-05, -7.8151669e-07, 1.8021255e-08, 0.0, 0.0),
    14: (-5.47659, 2.7989837e-02, 5.7515836e-03, -9.0678307e-03, 2.861551e-03, -3.0472972e-04, -3.434248e-05, 1.4396791e-05, -1.8296425e-06, 1.0913454e-07, -2.5652794e-09, 0.0),
    15: (-1.45981, -9.9132813e-02, 2.0928582e-02, -1.3366178e-02, 8.0458026e-03, -2.6387959e-03, 5.101367e-04, -6.0618335e-05, 4.3608919e-06, -1.7423134e-07, 2.9639857e-09, 0.0),
    16: (-1.67628, -1.0759804e-01, 1.6299444e-02, 2.9196927e-03, -1.7967984e-03, 3.6470679e-04, -3.8753819e-05, 2.1304413e-06, -4.7496774e-08, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 8, 4: 10, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12717117B2/embodiment-2")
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

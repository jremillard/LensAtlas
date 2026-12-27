"""US8736980B2/embodiment-5: wide-angle lens, 5 elements, 1.32 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.32 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.154, 0.596, (1.544, 55.9)),  # 1
    (-2.944, 0.29, None),
    (-1.847, 0.373, (1.544, 55.9)),
    (-1.304, -0.033, None),
    (INF, 0.11, None),  # 5: stop
    (4.983, 0.9, (1.569, 71.3)),
    (-0.703, 0.222, None),
    (-0.317, 0.22, (1.64, 23.3)),
    (-0.902, 0.059, None),
    (0.493, 0.415, (1.544, 55.9)),  # 10
    (1.051, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.147, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.0, 1.38e-01, -5.6063e-02, 1.2138e-02, 1.0209e-02, -7.0825e-03, 1.4671e-03, 0.0),
    2: (-13.626, 5.6659e-01, -7.3169e-01, 9.0924e-01, -1.2692e-01, -6.148e-01, 5.3475e-01, 0.0),
    3: (-17.086, -5.9975e-02, -1.5849e+00, 9.9854e+00, -3.0384e+01, 3.5927e+01, 9.4103e-07, 0.0),
    4: (-16.393, -3.9608e-01, 7.9771e-01, -5.7207e+00, 1.8297e+01, 3.7781e+01, 4.2387e-08, 0.0),
    6: (1.26, 2.2722e-01, -4.6291e-01, -2.5082e+01, 1.946e+02, -6.365e+02, 8.1414e+02, 0.0),
    7: (-8.0068, -2.1604e+00, 7.9862e+00, -2.3178e+01, 3.7184e+01, -3.1348e+01, 1.1321e+01, 0.0),
    8: (-3.5179, -2.6625e+00, 1.7754e+01, -5.675e+01, 9.5795e+01, -8.1161e+01, 2.6092e+01, 1.7335e-02),
    9: (-0.25539, -6.2434e-01, 6.8902e+00, -1.6043e+01, 2.0753e+01, -1.457e+01, 4.3462e+00, 1.0972e-02),
    10: (-6.4318, -2.5858e-02, -4.4515e-01, 8.0335e-01, -8.0619e-01, 4.6936e-01, -1.4224e-01, 0.0),
    11: (-0.76248, -3.1098e-01, -2.0399e-01, 5.889e-01, -6.0362e-01, 3.2544e-01, -9.265e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736980B2/embodiment-5")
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

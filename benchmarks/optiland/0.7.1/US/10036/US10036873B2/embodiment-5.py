"""US10036873B2/embodiment-5: wide-angle lens, 6 elements, 2.63 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.63 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (1000.0, 0.29, (1.544, 55.9)),  # 1
    (-9.616, 0.03, None),
    (1.529, 0.3, (1.544, 55.9)),
    (2.044, 0.085, None),
    (INF, 0.143, None),  # 5: stop
    (-50.0, 0.407, (1.544, 55.9)),
    (-1.943, 0.03, None),
    (-18.947, 0.27, (1.66, 20.4)),
    (6.399, 0.356, None),
    (-1.628, 0.743, (1.544, 55.9)),  # 10
    (-0.688, 0.124, None),
    (4.391, 0.509, (1.547, 40.9)),
    (0.767, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.215, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (90.0, 6.1008e-02, -6.5987e-02, 4.064e-02, -9.1123e-03, 0.0, 0.0, 0.0),
    2: (-90.0, 1.1694e-02, -1.5979e-02, 2.4028e-02, -5.8061e-03, 0.0, 0.0, 0.0),
    3: (-1.4328, -1.3207e-01, 3.435e-02, -2.2226e-01, 1.7213e-01, 0.0, 0.0, 0.0),
    4: (-25.682, 1.6593e-01, -8.1817e-01, 7.179e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-13.651, -9.9837e-03, -3.2052e-01, 4.4651e-01, -7.1234e-01, 0.0, 0.0, 0.0),
    7: (-0.55478, -2.6561e-01, 2.28e-01, -5.9142e-01, 3.5443e-01, -3.6054e-01, 0.0, 0.0),
    8: (-6.6605, -5.1132e-01, 5.7324e-01, -2.6864e+00, 7.5971e+00, -1.2976e+01, 9.2304e+00, 0.0),
    9: (-24.486, -2.1475e-01, 1.3636e-02, -1.3521e-01, 5.9454e-01, -1.1156e+00, 7.2944e-01, 0.0),
    10: (0.18462, -8.329e-02, 8.0594e-01, -3.667e+00, 8.428e+00, -1.04e+01, 6.565e+00, -1.6342e+00),
    11: (-2.4086, -4.208e-02, -4.2246e-01, 1.0811e+00, -1.6756e+00, 1.5266e+00, -6.8905e-01, 1.1922e-01),
    12: (1.561, -8.3568e-02, -9.3775e-02, 1.1473e-01, -5.8565e-02, 1.532e-02, -1.9121e-03, 8.4922e-05),
    13: (-5.0714, -7.0014e-02, 1.8635e-02, -2.2786e-03, -4.5483e-04, 1.7952e-04, -2.3256e-05, 1.1639e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10036873B2/embodiment-5")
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

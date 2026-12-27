"""US12591115B2/embodiment-7: wide-angle lens, 5 elements, 2.46 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 380.0
STOP = 1
EPD = 2.46 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.099, None),  # 1: stop
    (1.48627, 0.443, (1.545, 56.1)),
    (5.3237, 0.17, None),
    (INF, 0.142, None),
    (-18.6958, 0.262, (1.669, 19.5)),  # 5
    (12.7533, 0.089, None),
    (-3.5249, 0.455, (1.544, 56)),
    (-4.0024, 0.117, None),
    (1.96782, 0.29, (1.544, 56)),
    (7.4275, 0.176, None),  # 10
    (0.65961, 0.335, (1.544, 56)),
    (0.53739, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.273, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.026385, -1.38021586e-01, 1.91023944e+00, -1.74908527e+01, 1.00976912e+02, -4.60271479e+02, 1.6982735e+03, -4.33901929e+03, 6.27459805e+03, -3.76446055e+03, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.594126, -2.09049044e-01, 1.8129659e+00, -1.98484951e+01, 1.00011111e+02, -1.89880869e+02, -4.73506638e+02, 3.16230426e+03, -6.00396053e+03, 4.0411656e+03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-99.0, 3.93715109e-04, -6.44942728e+00, 6.55443493e+01, -4.39120774e+02, 1.85954445e+03, -4.98059277e+03, 8.09436811e+03, -7.16807683e+03, 2.61334226e+03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-80.3891, 7.09252678e-02, -1.82603557e+00, 1.08292277e+01, -4.56371657e+01, 1.28117195e+02, -2.3139151e+02, 2.52116745e+02, -1.47286829e+02, 3.48631841e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.36401096e-01, 1.78245374e+00, -1.02375468e+01, 3.7345633e+01, -7.99906391e+01, 1.00125271e+02, -7.11269171e+01, 2.602979e+01, -3.73445863e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-0.118346, -3.80348769e-01, -2.15813561e+00, 1.66116928e+01, -6.35204269e+01, 1.53143428e+02, -2.45177705e+02, 2.68774334e+02, -2.00764351e+02, 9.74678255e+01, -2.75674236e+01, 3.42673391e+00, 0.0, 0.0, 0.0),
    9: (-0.154229, 3.98356836e-01, -1.63364211e+00, 5.91408051e+00, -1.60688045e+01, 2.75381983e+01, -3.10781391e+01, 2.41912253e+01, -1.33508734e+01, 5.28220569e+00, -1.49138529e+00, 2.93632796e-01, -3.83027485e-02, 2.97230738e-03, -1.03702948e-04),
    10: (3.6416, 7.9143075e-02, 2.18442459e+00, -6.92134022e+00, 9.9004542e+00, -8.00112662e+00, 3.36415221e+00, -2.19157667e-02, -8.55893444e-01, 5.44003527e-01, -1.8590302e-01, 3.95267204e-02, -5.23415364e-03, 3.96892947e-04, -1.32016329e-05),
    11: (-1.03033, -1.58063511e+00, 3.07583408e+00, -6.32335394e+00, 1.05047979e+01, -1.27272405e+01, 1.10057694e+01, -6.79973594e+00, 3.0175229e+00, -9.62559336e-01, 2.18709795e-01, -3.4536502e-02, 3.60176341e-03, -2.23022817e-04, 6.20847935e-06),
    12: (-0.99685, -1.63864735e+00, 2.7690941e+00, -4.32231458e+00, 5.37367058e+00, -5.03803939e+00, 3.49891935e+00, -1.78891527e+00, 6.70931307e-01, -1.83393992e-01, 3.60204953e-02, -4.94353747e-03, 4.4957767e-04, -2.43259216e-05, 5.92520648e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12591115B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

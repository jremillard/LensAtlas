"""US12372746B2/embodiment-6: wide-angle lens, 5 elements, 2.24 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 2.24 / 2.28
HALF_FIELD = 52.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.068, None),  # 1
    (1.3863, 0.234, (1.544, 56)),
    (2.7455, 0.05, None),
    (INF, 0.156, None),  # 4: stop
    (61.8661, 0.319, (1.562, 44.6)),  # 5
    (-2.2407, 0.29, None),
    (-0.9107, 0.162, (1.697, 16.3)),
    (-0.9091, -0.161, None),
    (INF, 0.192, None),
    (-1.997, 0.296, (1.544, 56)),  # 10
    (-40.6375, 0.158, None),
    (0.6162, 0.407, (1.587, 28.3)),
    (0.5952, 0.466, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.336, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (2.48447, -3.06194389e-01, 1.2099427e+00, -1.45011625e+01, 6.53168372e+01, -1.60349845e+02, 1.50270994e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (12.5111, -2.09462724e-01, -1.4452315e+00, 9.28586604e+00, -6.40569902e+01, 2.0172944e+02, -2.59626233e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (90.0, -3.23317391e-01, -5.90269708e-01, -5.40289406e+00, 2.99374762e+01, -1.22583702e+02, 1.63366328e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (7.05507, -3.83914201e-01, 1.25191604e-01, -5.1455332e+00, 1.43768089e+01, -1.63577391e+01, 3.93715747e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.866783, -1.50605099e+00, 8.57045077e+00, -4.95656205e+01, 1.54358493e+02, -1.11088078e+02, -4.20307435e+02, 9.32028093e+02, -5.61154232e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-3.72278, 1.28600552e+00, -1.4435735e+01, 6.17854066e+01, -1.93972857e+02, 5.07645265e+02, -9.39775665e+02, 1.06698104e+03, -6.57585205e+02, 1.68466936e+02, 0.0, 0.0, 0.0, 0.0),
    10: (-67.2982, 3.68101365e+00, -2.18869474e+01, 8.76008146e+01, -2.57619441e+02, 5.50142695e+02, -8.38056491e+02, 8.93021385e+02, -6.46634119e+02, 3.01911582e+02, -8.16893519e+01, 9.70224385e+00, 0.0, 0.0),
    11: (64.5983, -1.27313724e+00, 1.55283918e+01, -7.13462669e+01, 1.98337401e+02, -3.81395399e+02, 5.3600419e+02, -5.62680384e+02, 4.41799271e+02, -2.55605714e+02, 1.05513271e+02, -2.93196838e+01, 4.90112147e+00, -3.71469445e-01),
    12: (-4.57967, -7.25314769e-01, 2.30450884e+00, -6.44295807e+00, 1.37043203e+01, -2.21422347e+01, 2.61190207e+01, -2.17346194e+01, 1.24541014e+01, -4.77734549e+00, 1.16739157e+00, -1.6387435e-01, 1.00405294e-02, 0.0),
    13: (-2.70453, -7.69263043e-01, 1.88593794e+00, -3.52897342e+00, 4.76480097e+00, -4.70392337e+00, 3.42204073e+00, -1.83556053e+00, 7.21745773e-01, -2.05137439e-01, 4.10052598e-02, -5.47036825e-03, 4.37504991e-04, -1.58701089e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372746B2/embodiment-6")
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

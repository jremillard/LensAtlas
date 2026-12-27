"""US11774728B2/embodiment-6: wide-angle lens, 7 elements, 3.45 mm, f/1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.45 / 1.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.2492, 0.504, (1.529, 58)),  # 1
    (-6.5043, 0.874, None),
    (INF, -0.282, None),  # 3: stop
    (2.0712, 0.389, (1.566, 37.4)),
    (3.8332, 0.248, None),  # 5
    (7.6033, 0.22, (1.701, 14.8)),
    (4.755, 0.082, None),
    (INF, -0.049, None),
    (7.5531, 0.661, (1.529, 58)),
    (-5.2944, 0.168, None),  # 10
    (7.1046, 0.25, (1.686, 18.4)),
    (7.7157, -0.23, None),
    (INF, 0.772, None),
    (-2.599, 0.747, (1.529, 58)),
    (-1.0573, 0.235, None),  # 15
    (3.2238, 0.532, (1.529, 58)),
    (0.9793, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.214, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (0.0, 8.28315017e-02, -2.60688637e-02, 9.56968924e-03, -2.76784567e-03, 5.45589592e-04, -6.17533184e-05, 2.91228434e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (8.62061, 1.25395368e-01, -4.82482286e-02, 3.56903446e-02, -2.06644882e-02, 8.34511377e-03, -1.86968108e-03, 1.62041908e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.71556, 3.45065217e-02, -2.93169119e-02, 4.46071249e-02, -5.04868921e-02, 3.75772393e-02, -6.92216258e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 2.54896658e-02, 9.42825109e-03, 1.48906163e-02, -1.42816571e-02, 2.75045381e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -7.45586889e-02, -2.34405933e-02, 2.22303405e-02, 5.75968348e-02, -2.40398036e-01, 3.06425059e-01, -1.29368952e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -5.21969815e-02, -2.95839545e-02, -7.72591179e-02, 1.67820005e-01, -8.43447776e-02, 1.07317515e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 3.05168882e-02, -3.34661776e-02, -1.20830072e-01, 2.4883767e-01, -1.47180948e-01, 2.44164014e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.32049621e-01, 6.35092453e-02, -4.46335225e-02, -5.34412711e-02, 1.25314846e-01, -8.2026623e-02, 1.73435197e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-90.0, -1.65735522e-01, -1.07599265e-01, 1.18658101e-01, -1.7497749e-01, 8.23422638e-02, 2.24572176e-02, -1.37844e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-42.3225, -5.72715516e-02, -1.66893017e-01, 3.43764531e-01, -5.20845157e-01, 5.18891219e-01, -3.28529694e-01, 1.25320881e-01, -2.51530314e-02, 1.98774876e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 1.97354023e-02, -8.51387834e-02, 7.67181629e-02, 2.8190211e-05, -3.62571566e-02, 2.07985814e-02, -4.6231269e-03, 3.68094519e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-0.960232, 1.38542542e-01, -2.44886881e-01, 2.29207217e-01, -9.27448681e-02, -4.00336874e-02, 7.69416597e-02, -4.53147819e-02, 1.42678957e-02, -2.56703073e-03, 2.49326773e-04, -1.01612399e-05, 0.0, 0.0, 0.0),
    16: (0.0, -1.00528874e-01, -1.73155884e-01, 3.05841519e-01, -2.5523962e-01, 1.35736727e-01, -4.98790863e-02, 1.31107639e-02, -2.5034581e-03, 3.48340531e-04, -3.50029476e-05, 2.47729044e-06, -1.17297418e-07, 3.33903942e-09, -4.32494593e-11),
    17: (-1.01866, -3.70008341e-01, 2.38126375e-01, -1.23453655e-01, 4.89478015e-02, -1.45635136e-02, 3.20814863e-03, -5.17059555e-04, 6.0027272e-05, -4.88970315e-06, 2.65862561e-07, -8.62549564e-09, 1.11700092e-10, 1.67032319e-12, -5.34564043e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774728B2/embodiment-6")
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

"""US12775150B2/embodiment-6: wide-angle lens, 6 elements, 1.8 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1.8 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (-18.9008, 0.85, (1.547, 62.7)),  # 1
    (2.0641, 0.755, None),
    (INF, 0.345, None),
    (-2.1859, 0.577, (1.535, 55.9)),
    (-1.5631, 0.03, None),  # 5
    (1.8377, 0.496, (1.587, 28.3)),
    (1.4447, 0.176, None),
    (INF, -0.056, None),  # 8: stop
    (2.1406, 0.827, (1.544, 56)),
    (-1.2444, 0.068, None),  # 10
    (6.7036, 0.35, (1.669, 19.5)),
    (1.6889, 0.199, None),
    (INF, 0.384, None),
    (1.9977, 0.514, (1.544, 56)),
    (2.022, 0.4, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.489, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-90.0, 5.64083e-03, -3.76127e-05, -1.5906e-04, 3.02877e-05, -2.25963e-06, 6.25603e-08, 0.0, 0.0, 0.0),
    2: (0.279501, 5.99949e-03, -9.50293e-03, 1.61548e-02, -1.1208e-02, 1.90649e-03, 2.23394e-04, 0.0, 0.0, 0.0),
    4: (-5.00777, -5.95229e-02, 1.16989e-01, -1.16563e-01, 6.94306e-02, -2.58872e-02, 4.57549e-03, 0.0, 0.0, 0.0),
    5: (-8.12185, 1.99805e-02, -1.2217e-03, 3.83235e-02, -7.86506e-02, 4.02052e-02, -3.7263e-03, 0.0, 0.0, 0.0),
    6: (-7.91578, 1.5361e-01, -9.4061e-02, -1.01091e+00, 3.75886e+00, -7.24238e+00, 6.72541e+00, -2.29725e+00, 0.0, 0.0),
    7: (-6.62647, -8.19425e-02, -2.9143e-01, 5.35426e+00, -3.34938e+01, 1.0855e+02, -1.80737e+02, 1.25428e+02, 0.0, 0.0),
    9: (-0.878452, -3.43665e-02, -1.6173e-01, 8.64397e-01, -5.21493e-01, -9.71678e+00, 2.83054e+01, -2.2184e+01, 0.0, 0.0),
    10: (-0.665909, -1.27765e-01, 9.69479e-01, -4.12511e+00, 7.89158e+00, -6.99124e+00, 8.55378e-01, 2.00639e+00, 0.0, 0.0),
    11: (22.4883, -5.34893e-01, 2.05757e+00, -9.35864e+00, 2.50787e+01, -4.25062e+01, 4.15712e+01, -1.97624e+01, 2.88817e+00, 0.0),
    12: (-14.866, -6.58175e-02, 2.22615e-01, -5.88323e-01, 5.8016e-01, 1.39277e-01, -7.60667e-01, 6.06657e-01, -1.65474e-01, 0.0),
    14: (-0.906446, -2.65292e-01, 2.33837e-01, -2.18468e-01, 1.91008e-01, -1.24587e-01, 5.39205e-02, -1.45122e-02, 2.21017e-03, -1.46946e-04),
    15: (-0.0182567, -2.2918e-01, 1.12812e-01, -5.3492e-02, 1.89022e-02, -5.51411e-03, 1.8436e-03, -6.77524e-04, 1.56e-04, -1.44661e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775150B2/embodiment-6")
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

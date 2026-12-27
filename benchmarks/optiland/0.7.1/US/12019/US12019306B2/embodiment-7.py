"""US12019306B2/embodiment-7: wide-angle lens, 6 elements, 2.17 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.17 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.6389, 0.359, (1.545, 56.1)),  # 1
    (4.4851, 0.262, None),
    (1.6415, 0.468, (1.614, 25.6)),
    (2.5794, 0.405, None),
    (INF, -0.042, None),  # 5: stop
    (2.7608, 0.879, (1.544, 55.8)),
    (-2.0941, -0.095, None),
    (INF, 0.327, None),
    (-2.7008, 0.27, (1.669, 19.5)),
    (-5.8809, 0.278, None),  # 10
    (-125.0, 0.915, (1.544, 56)),
    (-1.9003, 0.035, None),
    (1.5382, 0.709, (1.639, 23.5)),
    (0.9287, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.355, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.0, 3.86268281e-01, -5.10352282e-01, 5.91654269e-01, -5.30908192e-01, 3.54321498e-01, -1.72166392e-01, 5.96260026e-02, -1.42788648e-02, 2.24242312e-03, -2.07617183e-04, 8.58994032e-06, 0.0, 0.0, 0.0),
    2: (1.33008, 4.02289523e-01, -2.94973389e-01, -1.16129988e+00, 6.41266777e+00, -1.57374681e+01, 2.36184023e+01, -2.27974138e+01, 1.40625786e+01, -5.32561448e+00, 1.1219953e+00, -9.9951257e-02, 0.0, 0.0, 0.0),
    3: (0.0, 3.92670567e-02, -2.3345751e-01, 1.18919083e+00, -3.36313941e+00, 6.86304538e+00, -9.13344635e+00, 7.46522945e+00, -3.47824588e+00, 7.08461154e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.594792, 1.24951276e-01, 1.37567951e-01, -4.31433163e-01, 4.51623399e+00, -1.59210077e+01, 2.88818604e+01, -2.5665426e+01, 8.23219705e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-5.7922, 3.68217915e-02, 3.7772797e-01, -4.33292635e+00, 2.62657326e+01, -9.11220332e+01, 1.63142834e+02, -1.18755099e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.641591, -1.64187012e-01, -3.25196112e-01, 1.09959386e+00, -1.08418224e+00, -4.03391905e+00, 1.39031732e+01, -1.69995953e+01, 7.41877192e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.61039656e-01, -1.88877176e+00, 1.00758082e+01, -3.59788617e+01, 9.63557042e+01, -1.73965377e+02, 1.94349739e+02, -1.21310197e+02, 3.22527365e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 2.1425207e-01, -2.64170351e+00, 1.04279257e+01, -2.78439311e+01, 5.3592387e+01, -7.16837431e+01, 6.4534869e+01, -3.73714281e+01, 1.26095661e+01, -1.88767537e+00, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 5.33734273e-01, -1.59977997e+00, 3.39021393e+00, -5.38670621e+00, 6.28263003e+00, -5.3150718e+00, 3.24118627e+00, -1.40813656e+00, 4.24690186e-01, -8.44156137e-02, 9.9324735e-03, -5.23269719e-04, 0.0, 0.0),
    12: (-1.0, 9.38089791e-02, 7.7987126e-02, -3.30947612e-01, 9.38478021e-01, -1.72007311e+00, 1.95098387e+00, -1.43638087e+00, 7.12645977e-01, -2.41679622e-01, 5.54463315e-02, -8.2500963e-03, 7.19700702e-04, -2.79652316e-05, 0.0),
    13: (-1.0, -3.07667454e-01, 5.6078497e-02, 2.03011304e-01, -3.27585771e-01, 3.17560609e-01, -2.76728122e-01, 2.08621263e-01, -1.15159317e-01, 4.29081773e-02, -1.04182703e-02, 1.57764222e-03, -1.35259658e-04, 5.01442055e-06, 0.0),
    14: (-1.0, -5.24116865e-01, 4.76599646e-01, -3.662757e-01, 2.22717457e-01, -1.06521682e-01, 3.94714742e-02, -1.1084354e-02, 2.30725552e-03, -3.47619324e-04, 3.66711993e-05, -2.56030529e-06, 1.05840964e-07, -1.93816258e-09, -1.30302288e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12019306B2/embodiment-7")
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

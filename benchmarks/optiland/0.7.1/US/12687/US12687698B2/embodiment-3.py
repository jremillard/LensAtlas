"""US12687698B2/embodiment-3: miniature camera lens, 8 elements, 1.3 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1.3 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.4192, 0.61, (1.757, 47.7)),  # 1
    (3.3954, 2.65, None),
    (25.4633, 0.788, (1.487, 70.4)),
    (2.1386, 2.269, None),
    (-1.6108, 0.47, (1.544, 56)),  # 5
    (-1.8691, 0.0, None),
    (INF, 0.03, None),
    (2.733, 1.452, (1.702, 41.1)),
    (-7.68, 0.815, None),
    (INF, 0.086, None),  # 10: stop
    (-28.5714, 0.2, (1.68, 18.2)),
    (2.391, 0.025, (1.485, 53.2)),
    (2.0708, 0.901, (1.544, 56)),
    (-1.4455, -0.3, None),
    (INF, 0.333, None),  # 15
    (-464.9833, 0.242, (1.587, 28.3)),
    (3.1843, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.346, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (1.43082, 2.926301e-04, -1.3890092e-04, 4.3764051e-05, -8.2685761e-06, 9.3165825e-07, -6.6868121e-08, 3.1908247e-09, -1.0292527e-10, 2.2252155e-12, -3.0964619e-14, 2.5109814e-16, -9.0287113e-19, 0.0, 0.0),
    2: (-0.433069, 1.5507832e-03, -9.3005576e-04, 5.3851906e-04, -1.7272607e-04, 3.8198329e-05, -5.8643398e-06, 5.8633306e-07, -3.326927e-08, 8.0223991e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-75.8993, -5.1777184e-03, 3.2240464e-03, -7.9463276e-04, 9.1680671e-05, -5.1976198e-06, 1.1718196e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.312295, 1.2841745e-03, 1.4579162e-03, 3.2336524e-03, -2.1451821e-03, 4.5031268e-04, -3.2088898e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-4.20965, -8.7269742e-02, 9.2761679e-02, -7.7455948e-02, 5.4864427e-02, -2.820303e-02, 1.0102808e-02, -2.4806641e-03, 4.0134606e-04, -3.8756447e-05, 1.6952029e-06, 0.0, 0.0, 0.0, 0.0),
    6: (-6.70873, -7.431543e-02, 7.9222186e-02, -6.4317517e-02, 4.6074045e-02, -2.3591759e-02, 8.0277426e-03, -1.5815488e-03, 7.0040789e-05, 4.4431432e-05, -1.0203208e-05, 7.2414856e-07, 0.0, 0.0, 0.0),
    8: (0.0, 1.2256649e-02, -1.7746712e-02, 1.2427611e-02, -5.0640297e-03, 1.1176538e-03, -1.1152179e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -2.7264697e-03, 3.6640464e-03, -1.5840775e-03, 5.7755883e-04, -2.0808859e-04, 2.3326344e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-90.0, 1.1383764e-02, -8.223375e-02, 1.7819446e-01, -3.2876632e-01, 3.4447163e-01, -1.9895247e-01, 5.2048425e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-49.3756, 6.2079202e-01, -2.0599747e+00, 2.3861163e+00, 1.2786958e+01, -6.5204615e+01, 1.3749289e+02, -1.5640496e+02, 9.3629139e+01, -2.30698e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.040025, 3.6718843e-01, -1.6748399e+00, -6.4358876e+00, 6.998483e+01, -2.4449905e+02, 4.5804269e+02, -4.9138908e+02, 2.8451705e+02, -6.8899317e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-19.9551, -6.5102064e-01, 2.5840811e+00, -8.5966702e+00, 2.0580866e+01, -3.4344651e+01, 3.8666101e+01, -2.7942157e+01, 1.1688162e+01, -2.15106e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (90.0, -2.2243004e-01, 1.6715145e-02, 3.7710577e+00, -3.1534049e+01, 1.5166745e+02, -5.032217e+02, 1.2135568e+03, -2.1594049e+03, 2.8269935e+03, -2.6799197e+03, 1.783432e+03, -7.8773755e+02, 2.068254e+02, -2.4370559e+01),
    17: (-28.5711, -2.5150908e-01, 4.8648146e-01, -1.1310647e+00, 1.887878e+00, -3.7557912e-01, -1.0255997e+01, 3.772257e+01, -7.6517857e+01, 1.014616e+02, -9.110645e+01, 5.50027e+01, -2.140061e+01, 4.84871e+00, -4.8593261e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687698B2/embodiment-3")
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

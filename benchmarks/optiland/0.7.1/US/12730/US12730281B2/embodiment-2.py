"""US12730281B2/embodiment-2: camera lens, 4 elements, 13.49 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 13.49 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.527, None),  # 1: stop
    (5.2683, 1.284, (1.806, 40.7)),
    (-10.885, 0.284, None),
    (-16.4537, 0.3, (1.587, 28.3)),
    (5.8103, 0.03, None),  # 5
    (4.5998, 0.3, (1.669, 19.5)),
    (3.0624, 0.786, None),
    (-10.2918, 0.336, (1.544, 56)),
    (-7.4591, -0.02, None),
    (INF, 0.3, None),  # 10
    (INF, 13.54, (1.603, 60.6)),
    (INF, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.462, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    2: (-1.94901, 1.0000037e-03, -5.2683894e-05, -5.358538e-05, -2.1599944e-06, 4.0524932e-06, -6.8314988e-07, 3.7725917e-08, 0.0, 0.0, 0.0),
    3: (3.64126, 1.0359189e-02, -4.7317847e-03, 1.6470842e-03, -3.4816739e-04, 4.4519129e-05, -3.2751717e-06, 1.1216001e-07, 0.0, 0.0, 0.0),
    4: (-85.0808, 3.4756916e-02, -4.0860619e-02, 2.9411527e-02, -1.2969369e-02, 3.7735439e-03, -7.3361875e-04, 9.1251133e-05, -6.5091117e-06, 2.0094446e-07, 0.0),
    5: (0.0, 8.3761026e-02, -1.8862353e-01, 2.0554632e-01, -1.2793526e-01, 4.8674384e-02, -1.1432186e-02, 1.565669e-03, -1.000272e-04, -4.7650004e-07, 2.8310346e-07),
    6: (0.0, 4.4169779e-02, -1.4138589e-01, 1.7699427e-01, -1.2216928e-01, 5.0635179e-02, -1.2967731e-02, 2.0180446e-03, -1.7525787e-04, 6.509932e-06, 0.0),
    7: (-0.85091, -7.3846313e-03, -1.1731983e-02, 3.2125449e-02, -3.2426262e-02, 1.7525979e-02, -5.5893087e-03, 1.0747945e-03, -1.1618442e-04, 5.4213406e-06, 0.0),
    8: (-98.451, -5.9581728e-03, 2.2104767e-03, 4.2841271e-03, -5.2519118e-03, 2.8475004e-03, -8.6491068e-04, 1.484999e-04, -1.2410187e-05, 2.6307596e-07, 0.0),
    9: (-14.697, 1.6529366e-03, -2.0878077e-03, 5.915485e-03, -6.05731e-03, 3.5549038e-03, -1.2743196e-03, 2.7556887e-04, -3.3043465e-05, 1.663193e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-2")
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

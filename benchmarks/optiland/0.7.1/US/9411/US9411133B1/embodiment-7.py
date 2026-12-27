"""US9411133B1/embodiment-7: miniature camera lens, 5 elements, 8.51 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.51 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.63, None),  # 1: stop
    (2.109, 0.996, (1.54, 59.7)),
    (-103.049, 0.071, None),
    (5.821, 0.513, (1.64, 23.3)),
    (2.086, 0.492, None),  # 5
    (5.986, 0.301, (1.53, 55.8)),
    (5.932, 1.687, None),
    (-3.393, 0.414, (1.64, 23.3)),
    (-6.859, 0.32, None),
    (1.628, 0.457, (1.535, 55.7)),  # 10
    (1.594, 0.98, None),
    (INF, 0.42, (1.517, 64.2)),
    (INF, 1.188, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.034144, -5.388e-03, 8.8986e-03, -4.2494e-03, -1.9306e-03, 2.085e-03, -4.6613e-04, 0.0),
    3: (-43.275, -1.6981e-02, 2.7806e-02, -7.9366e-03, -1.0533e-03, 1.0057e-03, -2.2688e-04, 0.0),
    4: (-60.449, -4.2064e-02, 3.9066e-02, 3.6437e-03, -1.2032e-02, 4.8922e-03, -6.9478e-04, 0.0),
    5: (-6.2195, -3.8937e-02, 4.2143e-02, -2.2376e-02, 2.8573e-02, -1.5207e-02, 3.8011e-03, 0.0),
    6: (7.8926, -1.2756e-01, 1.0593e-01, -1.6945e-01, 2.3771e-01, -1.6244e-01, 5.3586e-02, -7.0337e-03),
    7: (16.31, -4.8105e-02, 3.8256e-02, -1.4672e-02, 2.8493e-02, -1.601e-02, 2.0586e-03, 0.0),
    8: (-90.0, -3.8958e-02, 2.6473e-02, -6.9046e-03, 1.7517e-03, -6.1827e-04, 1.2833e-04, -9.5735e-06),
    9: (1.8497, 5.1462e-03, -2.7854e-02, 2.6987e-02, -9.7577e-03, 1.7171e-03, -1.4637e-04, 4.879e-06),
    10: (-14.689, -1.294e-01, 1.8326e-02, 3.8856e-03, -1.1885e-03, 1.1511e-04, -4.5274e-06, 7.1598e-08),
    11: (-13.814, -1.0435e-01, 2.9377e-02, -6.049e-03, 9.5392e-04, -1.086e-04, 1.0394e-05, -5.1082e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411133B1/embodiment-7")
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

"""US12669682B2/embodiment-10: camera lens, 6 elements, 12 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10000.0
STOP = 5
EPD = 12 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.93, 1.898, (1.535, 56.3)),  # 1
    (30.5439, 0.07, None),
    (4.7983, 0.42, (1.66, 20.4)),
    (2.784, 0.634, None),
    (INF, -0.065, None),  # 5: stop
    (8.944, 0.724, (1.544, 56)),
    (14.0231, 0.533, None),
    (13.4708, 0.906, (1.68, 18.2)),
    (26.1414, -0.277, None),
    (INF, 1.465, None),  # 10
    (-1.3629, 0.448, (1.587, 28.3)),
    (-1.7912, 0.037, None),
    (3.6377, 0.903, (1.544, 56)),
    (5.4664, 4.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.728, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-0.303363, 6.84358197e-04, 1.63568613e-05, -4.71370012e-05, 2.74019585e-05, -9.36947788e-06, 1.99120261e-06, -2.67845595e-07, 2.1922673e-08, -1.00694239e-09, 2.02452495e-11, 0.0, 0.0),
    2: (0.0, 1.54901008e-03, 2.40422766e-03, -3.67963558e-03, 2.70903387e-03, -1.27144876e-03, 4.0527472e-04, -8.98960479e-05, 1.38864593e-05, -1.46412371e-06, 1.00410932e-07, -4.03599821e-09, 7.21354695e-11),
    3: (0.0, -2.01518786e-02, 8.14119202e-03, -6.56745106e-03, 4.69766312e-03, -2.37632173e-03, 8.41829262e-04, -2.10413706e-04, 3.68835898e-05, -4.4287058e-06, 3.46485426e-07, -1.58971519e-08, 3.24155116e-10),
    4: (0.0, -2.97632692e-02, 6.54941342e-03, -3.79536714e-03, 2.75294902e-03, -1.68468836e-03, 7.43403909e-04, -2.27395929e-04, 4.66351938e-05, -6.097038e-06, 4.58718569e-07, -1.50891871e-08, 0.0),
    6: (3.75784, -7.15153602e-03, 2.31274161e-04, 4.63114777e-06, -2.89072791e-06, -6.72836057e-05, 6.84515208e-05, -3.18533604e-05, 8.39994713e-06, -1.29200162e-06, 1.08467972e-07, -3.82374123e-09, 0.0),
    7: (-30.2787, -1.0511122e-02, 4.35665396e-04, 1.16200289e-03, -1.28429103e-03, 7.44063769e-04, -2.73341408e-04, 6.43531033e-05, -9.33432125e-06, 7.56285316e-07, -2.61059762e-08, 0.0, 0.0),
    8: (8.78877, -1.69555883e-02, 4.92484566e-04, 1.72239012e-05, -3.55050553e-05, -2.00521101e-05, 1.65322579e-05, -5.52492947e-06, 9.60851093e-07, -6.79079784e-08, 0.0, 0.0, 0.0),
    9: (67.4223, -1.57884382e-02, 2.84780999e-04, -9.43457866e-04, 9.68586451e-04, -6.33692963e-04, 2.64074258e-04, -7.28132772e-05, 1.3246634e-05, -1.51765804e-06, 9.95321538e-08, -2.94865099e-09, 0.0),
    11: (-0.992722, 9.0944689e-02, -1.00377739e-01, 9.47485421e-02, -7.05668788e-02, 3.99776592e-02, -1.65909582e-02, 4.92653956e-03, -1.02228497e-03, 1.42626876e-04, -1.24529962e-05, 5.87297134e-07, -1.01662393e-08),
    12: (-1.00891, 3.12509407e-02, -2.86212785e-02, 2.89556286e-02, -2.15410317e-02, 1.18596585e-02, -4.6847688e-03, 1.31589276e-03, -2.60377839e-04, 3.54423849e-05, -3.15579728e-06, 1.65323926e-07, -3.85992519e-09),
    13: (-0.0040143, -6.6612104e-02, 3.28273036e-02, -1.66480442e-02, 6.65790438e-03, -2.01105516e-03, 4.48591664e-04, -7.28722361e-05, 8.47116878e-06, -6.84010514e-07, 3.63372414e-08, -1.13904968e-09, 1.59211303e-11),
    14: (0.211706, -3.47175649e-02, 1.12969636e-02, -4.59114902e-03, 1.59253311e-03, -4.32225121e-04, 8.81394828e-05, -1.32559745e-05, 1.44409982e-06, -1.10677669e-07, 5.65689965e-09, -1.73114089e-10, 2.40085076e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12669682B2/embodiment-10")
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

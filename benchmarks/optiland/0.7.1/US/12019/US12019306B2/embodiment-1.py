"""US12019306B2/embodiment-1: wide-angle lens, 6 elements, 1.94 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.94 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.1108, 0.692, (1.545, 56.1)),  # 1
    (-500.0, 0.976, None),
    (1.4981, 0.376, (1.614, 26)),
    (2.3002, 0.299, None),
    (INF, 0.005, None),  # 5: stop
    (5.4943, 0.676, (1.542, 62.9)),
    (-1.952, -0.125, None),
    (INF, 0.347, None),
    (-5.2949, 0.3, (1.705, 14)),
    (INF, 0.508, None),  # 10
    (23.5157, 0.665, (1.544, 56)),
    (-0.9368, 0.035, None),
    (1.7549, 0.357, (1.614, 26)),
    (0.6258, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (-11.6067, 9.03646236e-02, -4.88787163e-02, 2.07555285e-02, -6.49330924e-03, 1.43750453e-03, -2.16581251e-04, 2.1016355e-05, -1.18266979e-06, 2.92996469e-08, 0.0, 0.0, 0.0, 0.0),
    2: (99.0, 2.31882893e-01, -9.51527022e-02, -3.6062924e-02, 1.3419981e-01, -1.388834e-01, 7.83493691e-02, -2.4973967e-02, 4.10915245e-03, -2.63676204e-04, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 3.70066756e-02, 1.26943877e-01, -1.01242808e+00, 3.97042477e+00, -9.05035816e+00, 1.23933056e+01, -9.33155838e+00, 2.84654806e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.60752022e-01, -1.91873899e-01, 1.06690805e+00, -7.41173595e-01, -7.75119373e+00, 3.57568472e+01, -6.17829547e+01, 3.79540198e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-11.7892, 1.0980164e-02, 6.49867682e-02, -2.38484681e-01, 8.46382219e-01, -3.09152192e+00, 3.76304071e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.60862, -1.94042493e-01, 1.61713138e-01, -3.598045e-01, 1.49632645e-01, -2.02378943e-01, 1.91172098e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.42902535e-01, 1.74646489e-01, 1.51655526e+00, -8.74943141e+00, 2.26628355e+01, -3.29261631e+01, 2.45275369e+01, -7.09215035e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -2.25254034e-01, 8.83135924e-02, 5.60754902e-01, -1.76753436e+00, 2.69820965e+00, -2.3965578e+00, 1.15573034e+00, -2.2895504e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (99.0, 1.70677361e-01, -3.30536277e-01, 3.79590956e-01, -3.07525899e-01, 1.78082208e-01, -7.13772632e-02, 1.86687898e-02, -2.90568572e-03, 2.0724598e-04, 0.0, 0.0, 0.0, 0.0),
    12: (-8.49282, 1.34520402e-01, -8.00450118e-02, -2.1278285e-01, 4.80660308e-01, -4.83354685e-01, 2.99777671e-01, -1.22530261e-01, 3.29835784e-02, -5.61248051e-03, 5.45968341e-04, -2.30935345e-05, 0.0, 0.0),
    13: (-0.633681, -2.2918451e-01, 7.87844633e-02, -2.42592412e-02, -8.94438864e-02, 1.85007023e-01, -1.66883007e-01, 8.92641635e-02, -3.09840893e-02, 7.19099627e-03, -1.1112077e-03, 1.09950324e-04, -6.30991967e-06, 1.5982047e-07),
    14: (-5.0424, -7.22054519e-02, 3.92292805e-02, -5.42689704e-02, 5.53747739e-02, -3.53510543e-02, 1.52306873e-02, -4.65462214e-03, 1.02838999e-03, -1.63526222e-04, 1.82390697e-05, -1.3524326e-06, 5.97914643e-08, -1.19123774e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12019306B2/embodiment-1")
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

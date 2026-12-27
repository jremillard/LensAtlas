"""US11314050B2/embodiment-9: miniature camera lens, 8 elements, 5.69 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.69 / 1.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.641, None),  # 1: stop
    (3.533, 0.771, (1.545, 56.1)),
    (9.063, 0.02, None),
    (2.59, 0.235, (1.679, 18.4)),
    (2.593, 0.426, None),  # 5
    (INF, 0.349, None),
    (-195.313, 0.336, (1.679, 18.4)),
    (-47.962, 0.02, None),
    (-229.606, 0.263, (1.639, 23.5)),
    (6.146, 0.113, None),  # 10
    (INF, -0.066, None),
    (7.57, 1.173, (1.544, 56)),
    (269.542, 0.282, None),
    (4.631, 0.68, (1.562, 44.6)),
    (3.464, 0.158, None),  # 15
    (2.035, 0.659, (1.544, 56)),
    (-188.679, 0.897, None),
    (-13.062, 0.35, (1.534, 55.9)),
    (2.611, 0.56, None),
    (INF, 0.11, (1.517, 64.2)),  # 20
    (INF, 0.556, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.05387, 4.5974e-03, -8.8344e-04, -8.5696e-04, 1.3077e-03, -6.0344e-04, 1.3052e-04, -1.0982e-05, 0.0, 0.0),
    3: (-99.0, -4.153e-02, 3.9438e-02, -1.8042e-02, 4.814e-03, -6.8608e-04, 3.8796e-05, 0.0, 0.0, 0.0),
    4: (-6.6463, -1.4312e-02, -1.9189e-02, 3.0911e-02, -1.9234e-02, 6.4091e-03, -1.1297e-03, 8.3137e-05, 0.0, 0.0),
    5: (-4.5732, 1.846e-02, -5.1369e-02, 4.2622e-02, -1.8801e-02, 4.2737e-03, -4.0056e-04, 0.0, 0.0, 0.0),
    7: (-99.0, 1.2173e-02, -3.0855e-02, 5.2873e-03, -7.096e-04, 5.3096e-04, -1.0803e-04, 0.0, 0.0, 0.0),
    8: (-99.0, 6.89e-02, -7.4555e-02, 2.9837e-02, -6.1939e-03, 5.7945e-04, 0.0, 0.0, 0.0, 0.0),
    9: (90.0, 2.4018e-03, -2.523e-02, 2.5354e-02, -1.011e-02, 1.7396e-03, -1.0558e-04, 0.0, 0.0, 0.0),
    10: (4.1332, -5.2518e-02, 1.6565e-02, -1.3403e-03, 3.971e-04, -5.3271e-04, 1.4793e-04, -1.2842e-05, 0.0, 0.0),
    12: (5.1893, 5.3577e-03, -1.3508e-02, 6.7561e-03, -1.5311e-03, 1.5083e-04, -1.0665e-06, -5.7391e-07, 0.0, 0.0),
    13: (90.0, -3.0806e-02, 1.5587e-02, -1.0595e-02, 3.8383e-03, -7.4337e-04, 7.395e-05, -2.9214e-06, 0.0, 0.0),
    14: (-59.873, 1.7289e-03, 2.8606e-03, -4.4874e-03, 1.4402e-03, -3.7219e-04, 8.4162e-05, -1.0693e-05, 5.0813e-07, 0.0),
    15: (-6.1866, -1.3528e-01, 7.3277e-02, -2.7914e-02, 6.6565e-03, -1.0401e-03, 1.1068e-04, -7.2841e-06, 2.1496e-07, 0.0),
    16: (-0.70247, -6.3664e-02, 6.4182e-03, 7.3294e-04, -1.856e-03, 7.2607e-04, -1.3597e-04, 1.2692e-05, -4.6653e-07, 0.0),
    17: (-99.0, 9.1981e-02, -5.8061e-02, 1.8445e-02, -3.7362e-03, 4.9469e-04, -4.2291e-05, 2.2505e-06, -6.8088e-08, 9.0052e-10),
    18: (9.3821, -6.1133e-02, -3.524e-03, 8.0553e-03, -2.2045e-03, 3.0998e-04, -2.5933e-05, 1.3057e-06, -3.6682e-08, 4.4343e-10),
    19: (-1.6981, -8.3365e-02, 2.071e-02, -3.0238e-03, 2.4783e-04, -7.8099e-06, -4.2273e-07, 5.0517e-08, -1.8635e-09, 2.5048e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11314050B2/embodiment-9")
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

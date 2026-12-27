"""US12782691B2/embodiment-5: miniature camera lens, 6 elements, 3.159 mm, f/2.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.159 / 2.49
HALF_FIELD = 35.275

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.096, None),  # 1: stop
    (-255.912, 0.182, (1.5584, 54.16)),
    (3.674, 0.106, None),
    (2.366, 0.963, (1.648, 21)),
    (1.366, 0.043, None),  # 5
    (1.501, 0.606, (1.5437, 66)),
    (6.537, 0.177, None),
    (2.422, 2.543, (1.9, 40)),
    (INF, 0.236, None),
    (18.679, 0.195, (1.6499, 21.26)),  # 10
    (3.743, 0.012, None),
    (0.891, 0.39, (1.5444, 55.81)),
    (0.878, 0.402, None),
    (INF, 0.11, (1.52, 64.2)),
    (INF, 0.552, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (97813.0, 4.205e-01, -3.9676e-01, -5.4475e-01, 1.0493e+01, -5.2564e+01, 1.4856e+02, -2.4464e+02, 2.1719e+02, -7.9803e+01),
    3: (-29.453, 4.9698e-01, -5.0815e-01, 6.0831e-02, 1.7608e+01, -1.3537e+02, 5.5888e+02, -1.3304e+03, 1.7094e+03, -9.0339e+02),
    4: (-9.7971, -2.0596e-02, 2.3429e-01, -5.5179e+00, 5.2851e+01, -2.9401e+02, 1.011e+03, -2.1055e+03, 2.4294e+03, -1.1831e+03),
    5: (-6.1134, -2.2836e-01, 1.6868e+00, -9.287e+00, 3.2877e+01, -7.8024e+01, 1.2147e+02, -1.1769e+02, 6.403e+01, -1.4968e+01),
    6: (-11.321, -1.5741e-01, 1.6695e+00, -9.0783e+00, 3.0921e+01, -7.02e+01, 1.0452e+02, -9.6366e+01, 4.9534e+01, -1.0818e+01),
    7: (-418.9, -3.5234e-01, 5.05e-02, 1.2973e+00, -5.7495e+00, 1.3459e+01, -1.8758e+01, 1.5438e+01, -6.757e+00, 1.1906e+00),
    8: (-21.672, -4.5138e-02, -1.7012e-03, -3.4635e-02, 1.2021e-01, -1.8434e-01, 1.2236e-01, 3.0927e-02, -8.075e-02, 2.8278e-02),
    10: (-292.08, 7.2626e-01, -1.5363e+00, 1.8761e+00, -1.6776e+00, 1.1443e+00, -5.7553e-01, 1.9597e-01, -3.9535e-02, 3.5286e-03),
    11: (3.1506, 8.956e-01, -1.9348e+00, 2.1355e+00, -1.4948e+00, 6.9625e-01, -2.1863e-01, 4.5162e-02, -5.6075e-03, 3.1834e-04),
    12: (-1.7792, -1.2513e-01, -1.819e-03, -1.8907e-01, 4.0171e-01, -3.5191e-01, 1.6473e-01, -4.3022e-02, 5.9006e-03, -3.3035e-04),
    13: (-5.3936, 1.6405e-01, -5.121e-01, 6.2334e-01, -4.5501e-01, 2.1274e-01, -6.4714e-02, 1.2485e-02, -1.3911e-03, 6.8007e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782691B2/embodiment-5")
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

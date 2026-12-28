"""US10830998B2/embodiment-1: miniature camera lens, 5 elements, 3.61 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.61 / 2.21
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.895, 0.64, (1.5439, 56)),
    (-49.462, 0.108, None),
    (21.725, 0.258, (1.6613, 20.4)),
    (3.885, 0.763, None),  # 5
    (-26.121, 1.0, (1.5439, 56)),
    (-1.573, 0.239, None),
    (3.156, 0.308, (1.5346, 56.2)),
    (1.569, 0.588, None),
    (INF, 0.217, (1.615, 26)),  # 10
    (2.467, 0.522, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    2: (-1.2734, -2.703e-03, 1.6518e-02, -8.7438e-03, -3.9883e-03, -2.9941e-03, -7.0128e-03, -4.1906e-03, -6.8328e-03, -2.6115e-03, -1.9848e-03, -5.6164e-04, 1.3485e-03, 4.9574e-04, 4.5795e-03, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -8.2564e-03, -3.3832e-02, -2.1369e-02, -7.2873e-03, -1.0788e-04, -1.9141e-03, -4.7117e-04, -2.945e-03, -1.7939e-03, 2.6397e-03, 2.5757e-03, 1.2631e-03, 2.1374e-04, -5.2717e-04, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 7.2144e-03, -2.8714e-02, 1.0798e-02, -1.1613e-03, 4.9723e-03, 6.7363e-03, 6.0194e-03, 4.5625e-03, 3.2336e-03, 1.952e-03, 5.6553e-04, -9.4054e-04, -1.0076e-03, -9.7223e-04, -1.3436e-03, -4.1463e-05, -1.9035e-04, 4.1787e-04),
    5: (1.1041, 5.7379e-03, 2.8334e-02, 3.0583e-02, -1.0648e-02, 2.7861e-03, 1.1835e-03, 9.0581e-03, 3.5266e-03, 1.854e-03, 2.1151e-03, 4.0744e-04, -1.2658e-03, -1.2767e-03, -8.02e-04, -8.5246e-04, -2.6099e-04, -4.4196e-05, 1.3828e-04),
    6: (0.0, 6.0524e-03, 4.2009e-03, -2.0887e-02, 1.777e-03, 1.5126e-03, 5.4207e-03, -4.3961e-04, -5.32e-04, 1.2309e-03, -6.49e-04, -8.3074e-04, 5.0699e-04, 5.1554e-04, 2.9463e-04, 8.1066e-05, -1.4675e-04, -1.9909e-04, 9.8622e-05),
    7: (-1.8213, 4.42e-02, -3.8279e-02, 4.1828e-05, 2.454e-03, 1.151e-03, 3.47e-04, 1.7627e-04, -4.4308e-04, -1.2629e-04, -7.0594e-05, -5.1128e-05, 8.5165e-06, 3.0044e-05, 2.1096e-05, 9.2443e-06, 2.2204e-06, 4.9581e-07, -2.7637e-06),
    8: (0.0, 8.3929e-02, -1.9791e-01, 1.2322e-02, 1.2867e-02, 2.5073e-03, 9.271e-05, 2.2347e-04, -8.2329e-04, -2.6595e-04, 1.0144e-04, 9.5612e-05, 2.7707e-05, 2.4611e-06, -3.5643e-06, -6.811e-06, -1.748e-06, 7.6489e-07, 3.4152e-07),
    9: (-3.4831, 4.7384e-02, -5.6678e-02, -1.3698e-02, 8.7945e-03, 2.1043e-03, -6.1634e-05, -1.8642e-04, -7.0919e-05, -1.9488e-05, -2.5398e-06, -7.2025e-07, 8.7e-07, 2.5809e-07, 1.0119e-07, 8.3274e-09, -1.47e-10, -1.8668e-09, -7.3234e-10),
    11: (-3.8636, -1.5863e-02, -2.893e-02, 2.9892e-04, 1.307e-03, 3.4219e-04, 4.9726e-05, 1.7718e-05, 4.9784e-06, -4.5673e-07, -1.8997e-07, -1.1589e-07, -8.8233e-08, -3.2681e-08, -8.748e-09, -1.8588e-09, -4.2314e-10, 2.0506e-10, 1.8432e-10),
}  # fmt: skip

ELEMENTS = {5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10830998B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

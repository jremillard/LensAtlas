"""US9645358B2/embodiment-2: miniature camera lens, 6 elements, 4.566 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.566 / 1.6
HALF_FIELD = 40.005

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 1.0, None),  # 1
    (INF, -0.354, None),  # 2: stop
    (2.432268508, 0.702, (1.565, 58)),
    (15.49285352, 0.239, None),
    (5.332731181, 0.23, (1.65, 21.4)),  # 5
    (2.945486977, 0.583, None),
    (25.02611108, 0.815, (1.565, 58)),
    (-3.410753533, 0.064, None),
    (-2.162359973, 0.23, (1.584, 30.2)),
    (-4.895337802, 0.583, None),  # 10
    (4.947072805, 0.843, (1.571, 51)),
    (-2.732723342, 0.52, None),
    (-2.897974089, 0.412, (1.514, 56.8)),
    (2.672141012, 0.2, None),
    (INF, 0.2, (1.517, 64.13)),  # 15
    (INF, 0.58, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.03224558, 3.190979e-03, 3.133411e-04, 5.417133e-04, -8.142544e-05, 0.0, 0.0),
    4: (-49.9968, -1.231125e-03, 1.010548e-03, 6.040756e-04, -4.15475e-04, 0.0, 0.0),
    5: (-49.99752, -1.313452e-02, 4.702609e-03, 1.212073e-03, -9.911839e-04, 0.0, 0.0),
    6: (-10.46379, 3.576069e-03, 1.131007e-02, -2.57197e-03, 8.714632e-04, 0.0, 0.0),
    7: (31.16978, -2.787376e-02, -3.386475e-03, -3.28879e-03, 4.290748e-04, 0.0, 0.0),
    8: (2.824097, -3.339306e-03, 3.064057e-03, -1.787276e-03, 2.116493e-04, 0.0, 0.0),
    9: (-2.687939, 8.191322e-03, 2.276312e-03, 9.372947e-04, -3.351114e-04, 0.0, 0.0),
    10: (-0.1758318, -4.247484e-03, 1.574645e-03, 2.284477e-04, 3.424662e-05, 0.0, 0.0),
    11: (-24.57522, -5.822425e-03, -1.627281e-04, -6.472091e-05, -1.722002e-05, -7.681133e-07, 3.488696e-07),
    12: (-7.201144, -5.135715e-04, 1.78031e-04, -8.025645e-05, -2.999167e-06, 3.761586e-07, 1.431293e-07),
    13: (-0.156518, -6.148447e-03, 1.240888e-04, 1.790379e-04, 1.534434e-05, 2.42847e-07, -1.398893e-07),
    14: (-11.58616, -1.015907e-02, 7.947056e-04, -5.545955e-05, -1.540871e-06, 9.675456e-08, -3.01786e-09),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9645358B2/embodiment-2")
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

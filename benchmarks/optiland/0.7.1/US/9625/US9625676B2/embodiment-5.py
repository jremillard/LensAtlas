"""US9625676B2/embodiment-5: wide-angle lens, 5 elements, 3.011 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.011 / 1.8
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.4416, 1.33397, (1.514, 56.8)),  # 1
    (1.09283, 3.810457, None),
    (INF, -0.41658, None),  # 3: stop
    (2.56144, 0.659919, (1.565, 58)),
    (9.73013, 0.372345, None),  # 5
    (3.99328, 0.529426, (1.565, 58)),
    (14.92539, 0.47637, None),
    (11.5211, 0.692245, (1.565, 58)),
    (-2.30886, 0.054224, None),
    (-2.89407, 0.611606, (1.65, 21.4)),  # 10
    (-11.6204, 0.1, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 2.474366, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.633536, 1.835e-03, 6.33517e-06, -5.90072e-06, -2.01256e-05, 2.06146e-06, -6.12583e-08),
    2: (-0.935763, 5.22219e-02, 3.32192e-03, 2.61514e-03, -4.78696e-04, 6.37064e-05, -2.30897e-05),
    4: (-1.728443, 1.2277e-02, 1.16552e-02, -7.35894e-03, 3.87301e-03, -8.89768e-04, 1.97479e-04),
    5: (43.837899, -2.04941e-02, 8.68459e-03, 2.72904e-03, -4.3212e-03, 1.49485e-03, 1.52558e-04),
    6: (-9.817479, -4.52849e-02, -1.36907e-03, -7.35731e-03, -2.86084e-03, 1.29334e-03, -3.80275e-04),
    7: (50.0, -7.07231e-02, -4.31754e-02, 4.38191e-02, -3.64585e-02, 1.6303e-02, -3.00154e-03),
    8: (27.184647, -4.81626e-02, 7.42561e-03, -3.41505e-02, 9.88966e-03, 6.24004e-03, -2.16587e-03),
    9: (-10.091811, -4.92108e-02, -1.74474e-03, -1.03425e-02, 3.72855e-03, 1.55483e-03, -5.13262e-04),
    10: (0.978597, 1.13572e-02, -2.74352e-02, -3.40823e-03, 1.3962e-02, -6.97756e-03, 1.15755e-03),
    11: (-47.502995, -7.47558e-03, 2.1401e-03, -6.222e-04, 2.29905e-05, 6.1449e-05, -7.98545e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625676B2/embodiment-5")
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

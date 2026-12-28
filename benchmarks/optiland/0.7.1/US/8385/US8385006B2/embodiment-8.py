"""US8385006B2/embodiment-8: miniature camera lens, 6 elements, 4.63 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.63 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, None),  # 1: stop
    (2.41342, 0.712, (1.517, 64.2)),
    (-5.5213, 0.123, None),
    (-6.7051, 0.3, (1.583, 30.2)),
    (72.0676, 0.372, None),  # 5
    (-19.2308, 0.3, (1.614, 25.6)),
    (15.1902, 0.735, None),
    (-3.1777, 0.649, (1.53, 55.8)),
    (-2.79284, 0.07, None),
    (1.76154, 0.669, (1.53, 55.8)),  # 10
    (2.21862, 0.15, None),
    (2.76652, 0.42, (1.544, 55.9)),
    (1.56114, 0.7, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.304, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.653053, -5.08112e-03, -6.4971e-03, -8.77555e-03, -3.55531e-03, 0.0, 0.0),
    3: (-17.4924, -2.16452e-02, -2.96536e-02, -5.28819e-03, 3.31555e-03, 0.0, 0.0),
    4: (-28.2346, -5.92365e-03, -2.6258e-02, -8.95736e-03, 1.89195e-02, -5.02605e-03, 0.0),
    5: (-77.0, -5.6881e-04, -5.40988e-03, -1.1638e-03, -3.62862e-03, 0.0, 0.0),
    6: (-2.26614, -3.90888e-03, 6.08392e-03, 6.46792e-04, -2.87004e-03, 0.0, 0.0),
    7: (-2.095, 2.90111e-02, -3.70138e-02, 3.70935e-02, -1.79563e-02, 3.82634e-03, 0.0),
    8: (-52.7329, 2.53046e-02, -4.12241e-02, 1.79116e-02, -4.91104e-03, 8.39015e-05, 0.0),
    9: (0.401796, -1.48295e-02, 1.96023e-02, -3.93335e-03, -3.37609e-04, 1.69969e-04, 0.0),
    10: (-11.1632, -6.78877e-02, 1.85545e-02, -8.30713e-04, -9.31168e-04, 1.23587e-04, 4.57693e-07),
    11: (-72.3176, -1.6787e-02, 5.1606e-03, -1.85847e-03, 1.43935e-04, 5.73756e-07, 0.0),
    12: (-159.273, -1.74539e-02, 1.80914e-03, 4.36023e-05, 8.57367e-06, 2.13791e-07, -3.75526e-07),
    13: (-4.85171, -3.08432e-02, 3.86432e-03, -1.88848e-04, -1.45262e-06, 1.05762e-06, -1.46229e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8385006B2/embodiment-8")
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

"""US9482847B1/embodiment-6: wide-angle lens, 6 elements, 3.202 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.202 / 2.4
HALF_FIELD = 50.001

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.019, None),  # 1: stop
    (2.718797781, 0.468, (1.565, 58)),
    (28.45024666, 0.271, None),
    (-9.911435762, 0.619, (1.565, 58)),
    (-2.711744868, 0.42, None),  # 5
    (-0.8375783, 0.359, (1.65, 21.4)),
    (-1.016932481, 0.05, None),
    (109.3059869, 0.8, (1.565, 58)),
    (-1.32093355, 0.05, None),
    (-1.63984928, 0.237, (1.65, 21.4)),  # 10
    (-1.398026532, 0.05, None),
    (16.18641495, 0.411, (1.607, 26.6)),
    (0.942617937, 0.6, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.496, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.533574, -4.148899e-02, -4.33596e-02, 1.531088e-02, -7.330333e-02, 0.0, 0.0),
    3: (13.59259, -8.560123e-02, -6.855367e-02, -3.59797e-02, -3.171853e-02, 0.0, 0.0),
    4: (42.91813, -1.110779e-01, -5.900091e-02, -3.38985e-02, -9.64098e-02, 0.0, 0.0),
    5: (-7.260579, -1.350026e-01, -1.188942e-02, -5.207262e-03, -1.6407e-02, 0.0, 0.0),
    6: (-0.8684821, 1.242346e-02, 4.356517e-02, 2.384762e-02, -3.886855e-03, 0.0, 0.0),
    7: (-0.9755421, 3.056477e-02, -3.580102e-03, 2.03429e-02, 1.267833e-04, 0.0, 0.0),
    8: (50.0, -1.566155e-02, -2.777111e-03, -5.211884e-04, 2.82789e-04, 0.0, 0.0),
    9: (-7.362394, -1.424094e-02, 5.121533e-03, 1.426417e-03, -6.988744e-04, 0.0, 0.0),
    10: (-30.44498, -8.378713e-03, -1.180107e-03, -9.27806e-04, 1.847226e-04, 4.432661e-05, -3.177369e-05),
    11: (-29.8475, -4.374818e-03, -1.375009e-03, 1.237652e-04, -3.498573e-05, -1.56286e-05, 2.048379e-06),
    12: (17.07193, -4.699986e-02, 7.6655e-03, -5.550166e-04, 2.669812e-05, 4.009994e-06, -2.554922e-06),
    13: (-6.884544, -2.020136e-02, 1.746632e-03, -4.435729e-05, -4.755952e-06, -1.840945e-07, 5.89374e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482847B1/embodiment-6")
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

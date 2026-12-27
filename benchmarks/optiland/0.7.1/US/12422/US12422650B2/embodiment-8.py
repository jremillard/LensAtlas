"""US12422650B2/embodiment-8: miniature camera lens, 5 elements, 1.99 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.99 / 2.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.299, 1.149, (1.535, 55.9)),  # 1
    (-1.5426, 0.05, None),
    (INF, 0.01, None),  # 3: stop
    (INF, 2.0, (1.945, 17.9)),
    (INF, 0.1, None),  # 5
    (INF, 0.03, None),
    (2.1338, 1.146, (1.534, 56)),
    (-2.1137, -0.27, None),
    (INF, 0.36, None),
    (16.6667, 0.422, (1.686, 18.4)),  # 10
    (-17.8571, 0.25, None),
    (-0.6971, 0.692, (1.544, 56)),
    (-0.9201, 0.07, None),
    (6.4119, 0.302, (1.686, 18.4)),
    (4.694, 0.34, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.273, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (-8.43694, -3.5933085e-01, 7.7394605e-01, -1.5374349e+00, 2.5986088e+00, -3.23699615e+00, 2.5482814e+00, -1.0274148e+00, 1.2612686e-01, 0.0, 0.0),
    2: (-10.6792, -2.6953967e-01, 6.8386618e-01, -2.1407299e+00, 8.2478708e+00, -2.6465282e+01, 5.2677976e+01, -5.398497e+01, 2.0645212e+01, 0.0, 0.0),
    7: (0.937478, 3.0671594e-02, 1.1627672e-01, -4.8151559e-01, 1.1191194e+00, -1.8597396e+00, 2.1437555e+00, -1.6169253e+00, 7.1273882e-01, -1.3961376e-01, 0.0),
    8: (1.55547, 7.3372644e-02, -1.8462013e+00, 9.3895124e+00, -2.1518748e+01, 2.832138e+01, -2.2839263e+01, 1.1216039e+01, -3.1060745e+00, 3.7560468e-01, 0.0),
    10: (-90.0, 3.0501101e-01, -4.3652625e+00, 1.3441609e+01, -1.7331686e+01, 2.4980988e+00, 2.0205189e+01, -2.5213519e+01, 1.2826919e+01, -2.4930061e+00, 0.0),
    11: (74.4742, 1.3052512e+00, -7.8788858e+00, 2.6909511e+01, -6.3875565e+01, 1.1271505e+02, -1.4125816e+02, 1.1445573e+02, -5.2442729e+01, 1.0202401e+01, 0.0),
    12: (-8.73275, -2.656848e-02, 3.6107486e-01, 3.2578899e+00, -1.8871143e+01, 4.9706146e+01, -7.5091757e+01, 6.5682908e+01, -3.0782651e+01, 5.9706882e+00, 0.0),
    13: (-5.90484, -1.9677687e+00, 9.7987597e+00, -3.2690191e+01, 9.4335674e+01, -2.0763342e+02, 3.1450947e+02, -3.1102459e+02, 1.9099759e+02, -6.6069235e+01, 9.8416809e+00),
    14: (22.2988, -2.4158741e+00, 8.0527536e+00, -1.293859e+01, 7.1777966e+00, 8.6160168e+00, -1.796419e+01, 1.325215e+01, -4.6790948e+00, 6.5925326e-01, 0.0),
    15: (-90.0, -8.2172763e-01, 2.3508193e+00, -3.3425041e+00, 1.9734897e+00, 9.1731982e-01, -2.2334185e+00, 1.4512114e+00, -4.3139782e-01, 5.007808e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422650B2/embodiment-8")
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

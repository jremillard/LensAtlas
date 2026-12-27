"""US9746643B2/embodiment-4: miniature camera lens, 5 elements, 4.202 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.202 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3, None),  # 1: stop
    (2.265839504, 0.808, (1.565, 58)),
    (8.690860795, 0.527, None),
    (-14.22889489, 0.631, (1.565, 58)),
    (-3.30202588, 0.271, None),  # 5
    (-0.74193412, 0.248, (1.65, 21.4)),
    (-1.22118858, 0.095, None),
    (2.525585268, 0.942, (1.583, 30.2)),
    (-2.774548403, 0.496, None),
    (-1.98119395, 0.33, (1.583, 30.2)),  # 10
    (15.86829171, 0.5, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.611, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.728787, 4.392605e-02, -6.333093e-03, -7.441343e-03, 3.548797e-03, 8.326414e-04, -1.256193e-03),
    3: (42.22615, -2.062158e-02, -2.351065e-02, 6.071074e-03, -2.670973e-03, -4.372711e-03, 1.537586e-03),
    4: (50.0, -5.859873e-02, -1.252445e-02, -2.37413e-02, 6.261608e-03, 4.237196e-03, -3.182012e-03),
    5: (3.764382, -3.316115e-02, -1.118568e-02, -6.947542e-04, -1.500384e-04, 1.009977e-04, -5.282669e-05),
    6: (-2.910285, -5.589003e-03, 6.168325e-03, -3.262817e-03, -2.666052e-03, -1.629242e-04, 5.81422e-04),
    7: (-4.123579, 1.456808e-02, 1.274874e-03, 4.514663e-04, -1.264821e-03, -1.529002e-04, 3.704809e-04),
    8: (-29.04585, -2.741635e-02, 2.95249e-03, 1.535417e-04, -2.13791e-04, -1.109131e-04, 3.017712e-05),
    9: (-1.199052, 2.313903e-03, 2.012551e-04, 1.209695e-03, 7.308202e-06, -7.127287e-05, 5.157536e-06),
    10: (-0.5274462, 1.518794e-02, -2.417287e-03, 6.902244e-04, 1.230465e-04, -1.462315e-06, -5.829476e-06),
    11: (7.326749, -1.469343e-02, 2.200914e-04, -3.833093e-05, 2.764342e-06, 4.286407e-08, -1.415128e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746643B2/embodiment-4")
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

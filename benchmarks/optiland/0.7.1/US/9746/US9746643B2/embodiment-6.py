"""US9746643B2/embodiment-6: miniature camera lens, 5 elements, 4.689 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.689 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.161, None),  # 1: stop
    (3.01192719, 0.733, (1.565, 58)),
    (9.421637837, 0.507, None),
    (3.43459039, 0.354, (1.65, 21.4)),
    (2.312881196, 0.381, None),  # 5
    (31.28111475, 0.939, (1.565, 58)),
    (-7.326192096, 0.565, None),
    (-3.376711742, 0.871, (1.565, 58)),
    (-1.287601945, 0.05, None),
    (2.900744957, 0.78, (1.583, 30.2)),  # 10
    (1.078636748, 0.6, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 1.063, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.535402, 2.08275e-02, 7.145606e-04, -2.543825e-03, 8.565422e-04, 2.729945e-04, -2.170476e-04),
    3: (-27.15541, -1.073248e-02, 3.186801e-03, -1.975121e-03, -6.414664e-04, 4.53282e-04, -2.132353e-04),
    4: (-12.60125, -5.261525e-02, -5.093252e-03, -1.59244e-03, 5.578372e-04, 2.855392e-04, -3.628428e-04),
    5: (-5.105631, -3.206506e-02, -7.282021e-04, 1.658718e-03, -3.523094e-04, -1.912872e-04, 4.530383e-05),
    6: (50.0, -9.901981e-03, 7.496969e-04, -4.089758e-05, 8.234584e-05, -4.010367e-04, 7.916187e-05),
    7: (-18.59382, -1.596918e-02, -3.446354e-03, 8.044274e-04, 1.656935e-05, -1.337763e-04, 1.688031e-05),
    8: (-16.70156, -1.526929e-02, -3.824708e-04, -6.977028e-04, -1.403571e-04, -1.648954e-05, 1.256451e-05),
    9: (-3.375565, -2.365253e-02, 1.681813e-03, -2.547813e-04, -1.681747e-04, -1.593035e-05, 1.076519e-05),
    10: (-14.42939, -1.723102e-02, -2.048496e-03, 3.394994e-05, 5.267951e-05, 8.642871e-06, -2.259826e-06),
    11: (-4.631718, -1.698217e-02, 8.623572e-04, -7.206398e-05, -2.098743e-08, 6.974444e-07, -6.501014e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746643B2/embodiment-6")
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

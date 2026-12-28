"""US8934180B2/embodiment-4: miniature camera lens, 5 elements, 1.92 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.92 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.024, None),  # 1: stop
    (1.521, 0.329, (1.544, 55.9)),
    (-6.123, 0.122, None),
    (-5.064, 0.37, (1.544, 55.9)),
    (-1.826, 0.149, None),  # 5
    (-0.722, 0.235, (1.64, 23.3)),
    (-1.952, 0.032, None),
    (100.0, 0.365, (1.544, 55.9)),
    (-1.106, 0.074, None),
    (0.694, 0.334, (1.544, 55.9)),  # 10
    (0.454, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.199, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-7.4728, 4.8149e-02, 0.0, -1.053e+00, 0.0, 1.3498e+00, 0.0, -1.5446e+01, 0.0, 1.5168e+00, 0.0, -7.3416e+00, 0.0, 0.0),
    3: (29.06, -6.182e-01, 0.0, -1.4664e+00, 0.0, 2.1912e+00, 0.0, -8.8151e+00, 0.0, -1.3288e+01, 0.0, 1.3759e+01, 0.0, 0.0),
    4: (24.74, -7.5193e-01, 0.0, 5.5199e-01, 0.0, -1.4125e+01, 0.0, 6.0118e+01, 0.0, -1.5745e+02, 0.0, 1.5385e+02, 0.0, 0.0),
    5: (-39.524, -1.4607e+00, 0.0, 3.4683e-01, 0.0, -9.5408e-01, 0.0, 2.7195e+00, 0.0, 8.5184e-01, 0.0, -3.1006e+00, 0.0, 0.0),
    6: (-0.97572, -1.5128e+00, 0.0, 2.9151e+00, 0.0, -1.8138e+00, 0.0, 1.4029e+01, 0.0, -3.3164e+01, 0.0, 2.4951e+01, 0.0, 0.0),
    7: (-1.602, -9.8828e-01, 0.0, 1.7444e+00, 0.0, -3.0619e-01, 0.0, -7.8476e-01, 0.0, 1.105e+00, 0.0, -4.1576e-01, 0.0, 0.0),
    8: (49.878, 1.5259e+00, 0.0, -6.1669e+00, 0.0, 1.5651e+01, 0.0, -2.6781e+01, 0.0, 2.5028e+01, 0.0, -9.8112e+00, 0.0, 0.0),
    9: (-1.2907, 1.7816e+00, 0.0, -2.555e+00, 0.0, 1.0092e+00, 0.0, 7.4644e-01, 0.0, -1.0213e+00, 0.0, 4.2213e-01, 0.0, -4.5201e-02),
    10: (-1.5505, -1.0739e+00, -4.4124e-02, 1.5574e+00, -5.5217e-03, -1.9012e+00, 2.2217e-03, 1.349e+00, 6.8971e-03, -5.357e-01, 3.6743e-03, 1.2509e-01, -9.1809e-04, -1.5717e-02),
    11: (-3.3057, -3.1818e-01, -9.1249e-02, 4.3955e-01, 1.921e-02, -4.4383e-01, -2.8865e-03, 2.8088e-01, -5.0124e-04, -9.9184e-02, -2.2926e-04, 1.724e-02, 1.1508e-04, -1.1121e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8934180B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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

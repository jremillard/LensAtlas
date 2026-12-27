"""US9958643B2/embodiment-4: miniature camera lens, 4 elements, 1.329 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.329 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.796358327, 0.175, (1.584, 29.88)),  # 1
    (0.752894203, 0.095, None),
    (INF, 0.05, None),  # 3: stop
    (0.69002414, 0.289, (1.545, 55.96)),
    (-5.470145447, 0.127, None),  # 5
    (-0.375226684, 0.175, (1.642, 22.46)),
    (-0.480949837, 0.05, None),
    (0.634776701, 0.175, (1.642, 22.46)),
    (0.628050498, 0.13, None),
    (INF, 0.21, (1.517, 64.13)),  # 10
    (INF, 0.446, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-15.5907, 3.931058e+00, -1.040453e+02, 2.548788e+03, -4.367449e+04, 4.647813e+05, -2.94407e+06, 1.013712e+07, -1.459442e+07, 1.874407e+01),
    2: (-32.77696, 6.407587e+00, -1.208225e+02, -4.252993e+01, 4.938506e+04, -1.098966e+06, 1.140707e+07, -5.908647e+07, 1.229646e+08, 0.0),
    4: (-0.1338964, -7.455663e-01, -4.905075e+01, 2.152711e+03, -6.180943e+04, 9.823348e+05, -9.044375e+06, 4.382259e+07, -8.582584e+07, 0.0),
    5: (-26.44155, -3.112638e-01, -7.316173e+01, 1.536768e+03, -3.005936e+04, 3.189116e+05, -1.714189e+06, 4.420446e+06, -4.104192e+06, 0.0),
    6: (-0.9444825, 1.474769e+00, -2.913984e+01, 1.861605e+02, -1.107176e+03, 8.405416e+04, -9.804138e+05, 4.31612e+06, -6.82218e+06, 0.0),
    7: (-0.8569895, -7.5847e+00, 2.026719e+02, -2.697091e+03, 1.921504e+04, -1.663989e+04, -5.393357e+05, 2.803448e+06, -4.349295e+06, 0.0),
    8: (-27.27253, -4.999799e+00, 6.751631e+01, -9.280684e+02, 7.954824e+03, -3.875688e+04, 8.940373e+04, -2.45374e+04, -1.771508e+05, 0.0),
    9: (-10.28315, -3.743632e+00, 2.859772e+01, -2.281186e+02, 1.278101e+03, -4.522034e+03, 9.165264e+03, -9.062636e+03, 2.609779e+03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9958643B2/embodiment-4")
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

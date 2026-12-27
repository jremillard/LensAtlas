"""US9581789B2/embodiment-5: miniature camera lens, 5 elements, 5.48 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.48 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.421, 0.79, (1.544, 55.9)),  # 1
    (-23.256, 0.062, None),
    (INF, -0.01, None),  # 3: stop
    (-13.528, 0.3, (1.544, 55.9)),
    (19.941, 0.286, None),  # 5
    (-2.201, 0.562, (1.65, 21.4)),
    (-3.554, 0.054, None),
    (-5.571, 0.239, (1.544, 55.9)),
    (-95.115, 1.134, None),
    (-3.456, 0.673, (1.535, 55.7)),  # 10
    (189.012, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.535, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.5843, 2.5894e-01, -2.4881e-01, 2.4474e-01, -1.9678e-01, 9.1308e-02, -2.7866e-02),
    2: (-90.0, -1.0217e-01, 1.2154e-01, -3.7263e-02, -8.1034e-02, 5.2825e-02, -8.4649e-03),
    4: (22.64, -2.0156e-02, 1.7066e-01, 6.1821e-01, -2.5463e+00, 3.5413e+00, -1.7114e+00),
    5: (63.815, 1.4128e-01, 1.9159e-03, 1.1783e+00, -5.2036e+00, 9.4421e+00, -5.8941e+00),
    6: (-17.588, -1.473e-01, 2.3453e-01, -3.4711e-01, 8.5103e-01, -7.8289e-01, 0.0),
    7: (-43.439, -3.151e-01, 1.4649e+00, -3.6267e+00, 4.891e+00, -2.4494e+00, 0.0),
    8: (-78.606, -1.6153e-01, 1.1573e+00, -2.7179e+00, 1.7319e+00, 1.6939e+00, -1.8073e+00),
    9: (90.0, 1.7489e-01, 1.924e-01, -9.4358e-01, 1.1951e+00, -6.7037e-01, 1.4654e-01),
    10: (-55.88, -1.9721e-01, 1.7009e-01, -5.5421e-02, 1.367e-03, -1.7526e-03, 1.2019e-03),
    11: (-75.487, -1.044e-01, 2.3405e-02, 1.4506e-02, -9.8563e-03, 1.8367e-03, -1.1817e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-5")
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

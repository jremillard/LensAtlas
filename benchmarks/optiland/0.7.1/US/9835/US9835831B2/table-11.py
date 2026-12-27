"""US9835831B2/table-11: miniature camera lens, 7 elements, 6.866 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.866 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.601476359, 0.889, (1.544, 55.96)),  # 1
    (6.947158259, 0.307, None),
    (INF, 0.1, None),
    (5.276720377, 0.3, (1.642, 22.46)),
    (4.503058022, 0.136, None),  # 5
    (24.443000967, 0.709, (1.544, 55.96)),
    (-9.832995605, 0.443, None),  # 7: stop
    (-126.659175869, 0.515, (1.544, 55.96)),
    (-11.818661867, 0.599, None),
    (-1.83031476, 0.982, (1.642, 22.46)),  # 10
    (-2.483182141, 0.1, None),
    (5.693008556, 1.579, (1.544, 55.96)),
    (-9.551309876, 0.815, None),
    (-5.217815016, 0.617, (1.584, 29.89)),
    (7.387853451, 0.366, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.4218427, 1.374568e-03, -6.187329e-04, 3.172341e-04, -1.043248e-04, 1.690748e-05, -1.990841e-06, 1.404622e-07),
    2: (-2.641534, -5.169524e-03, -6.014409e-04, 3.498418e-04, -1.170928e-04, 1.916946e-05, -9.902798e-08, -1.655272e-07),
    4: (-19.43524, -9.552506e-03, -8.655393e-03, 1.341537e-03, 5.822625e-04, -1.543434e-04, 7.303311e-07, -1.355712e-07),
    5: (-2.576642, -9.69442e-03, -4.272939e-03, 4.846662e-04, 1.935885e-04, -6.594969e-05, 9.554668e-08, -1.419891e-07),
    6: (-26.38477, 8.274332e-03, 1.471004e-03, -8.675639e-04, -2.908188e-04, 9.661237e-05, -1.766522e-06, 1.5588e-07),
    7: (12.51815, -9.269063e-03, -1.423521e-03, 1.056495e-03, -8.021186e-05, -1.073785e-04, 2.465907e-05, 6.551488e-07),
    8: (99.17239, -2.539792e-02, -2.476999e-03, -4.75222e-04, -1.249185e-05, 7.141822e-06, -7.021694e-06, 1.829315e-06),
    9: (21.40866, -1.193827e-02, -3.482473e-03, 1.403202e-04, -4.04028e-05, 2.163276e-06, -7.821445e-07, 5.380421e-07),
    10: (-0.4130031, 3.003641e-02, -6.618354e-03, 1.44088e-03, -6.554964e-05, 6.752684e-06, -2.888837e-06, 6.060977e-07),
    11: (-0.5748779, 8.447238e-03, -2.302313e-03, 5.287956e-04, -4.570815e-05, 3.520462e-06, -1.694344e-07, -2e-11),
    12: (-1.634525, -9.65755e-03, 1.669624e-03, -2.163588e-04, 1.257647e-05, -3.65521e-07, 6.48114e-09, -7.324e-11),
    13: (-64.77384, -8.14834e-03, 2.904242e-03, -3.847761e-04, 2.475592e-05, -8.498852e-07, 1.494319e-08, -1.0652e-10),
    14: (-0.04553673, -4.3e-03, 1.571107e-03, -1.638559e-04, 9.853622e-06, -3.369603e-07, 5.9882e-09, -4.124e-11),
    15: (-15.67468, -4.269638e-03, 4.118127e-04, -2.883837e-05, 1.306841e-06, -3.623542e-08, 5.5163e-10, -3.56e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835831B2/table-11")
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

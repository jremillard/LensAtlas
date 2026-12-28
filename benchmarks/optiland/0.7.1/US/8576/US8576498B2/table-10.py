"""US8576498B2/table-10: miniature camera lens, 5 elements, 3.94 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.94 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.220683, 0.611, (1.535, 56.3)),  # 1
    (-11.032079, 0.08, None),
    (INF, -0.01, None),  # 3: stop
    (3.461312, 0.383, (1.634, 23.8)),
    (1.56539, 0.24, None),  # 5
    (-6.543694, 0.843, (1.535, 56.3)),
    (-1.599168, 0.29, None),
    (-39.366986, 0.545, (1.607, 26.6)),
    (13.982833, 0.469, None),
    (3.629229, 0.723, (1.535, 56.3)),  # 10
    (1.590994, 0.405, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.816535, 1.37426e-02, 8.18924e-03, -8.11353e-03, 3.19571e-02, -2.73626e-02, 0.0, 0.0),
    2: (-20.0, 1.99005e-02, 3.42759e-02, -1.40477e-02, -1.71251e-01, 1.47055e-01, 0.0, 0.0),
    4: (-5.11018, -1.3003e-01, 9.27777e-02, -1.50886e-01, -2.12746e-02, 8.65661e-02, 0.0, 0.0),
    5: (-0.130008, -1.77328e-01, 5.69218e-02, -4.42934e-02, -7.32451e-02, 1.5495e-01, 0.0, 0.0),
    6: (20.0, -8.03876e-02, -2.81603e-01, 7.84469e-01, -2.0491e+00, 1.51126e+00, 0.0, 0.0),
    7: (-1.31275, -1.29542e-01, -7.01553e-02, 2.03122e-02, 1.07048e-02, -4.67978e-02, 0.0, 0.0),
    8: (-6179.68, -4.27384e-02, -6.70726e-02, 7.67598e-02, -2.11536e-02, -1.29295e-02, 7.10019e-03, 0.0),
    9: (46.8711, -2.67319e-02, -3.74279e-02, 7.28292e-02, -4.63053e-02, 1.23774e-02, -1.03624e-03, 0.0),
    10: (-2.78126, -2.38073e-01, 3.64501e-02, 1.7573e-02, -3.61504e-03, -2.58914e-03, -3.57369e-04, 2.06443e-04),
    11: (-4.78155, -1.1325e-01, 3.37049e-02, -6.8467e-03, 4.18856e-04, 4.19982e-05, -1.27808e-05, 8.046e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576498B2/table-10")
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

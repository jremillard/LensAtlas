"""US9482844B2/embodiment-8: miniature camera lens, 5 elements, 3.76 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.76 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.331, None),  # 1: stop
    (1.407, 0.628, (1.544, 55.9)),
    (15.524, 0.03, None),
    (9.476, 0.25, (1.639, 23.5)),
    (2.485, 0.348, None),  # 5
    (31.625, 0.271, (1.639, 23.5)),
    (22.414, 0.336, None),
    (-4.583, 0.665, (1.544, 55.9)),
    (-1.283, 0.569, None),
    (-16.944, 0.32, (1.544, 55.9)),  # 10
    (1.516, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.4032, 1.9387e-01, -9.0238e-02, 1.4748e-01, -3.4181e-01, 4.9152e-01, -2.7385e-01, 0.0),
    3: (75.885, -2.9502e-01, 1.0398e+00, -1.6442e+00, 1.4755e+00, -1.1186e+00, 4.4258e-01, 0.0),
    4: (-98.296, -3.4785e-01, 1.4252e+00, -2.6847e+00, 3.3354e+00, -2.9759e+00, 1.2254e+00, 0.0),
    5: (-11.444, -2.5264e-02, 5.3536e-01, -1.1695e+00, 2.1151e+00, -2.2473e+00, 1.0628e+00, 0.0),
    6: (-99.0, -2.5949e-01, 1.2741e-01, -2.6171e-01, 4.414e-01, -1.1403e-01, -7.5197e-02, 0.0),
    7: (-1.5808, -1.791e-01, 5.9272e-02, -7.2068e-02, 1.2619e-01, -8.6438e-03, -2.6605e-02, 0.0),
    8: (6.7652, 1.5558e-02, -2.1364e-02, 1.7043e-02, 2.8632e-02, -2.485e-02, 5.0874e-03, 0.0),
    9: (-6.1337, -2.081e-01, 2.7888e-01, -2.8434e-01, 2.1839e-01, -9.5188e-02, 2.0697e-02, -1.7676e-03),
    10: (-15.001, -2.4038e-01, 1.7337e-01, -8.6837e-02, 3.0134e-02, -6.2797e-03, 6.9661e-04, -3.1629e-05),
    11: (-9.1931, -1.2417e-01, 6.8169e-02, -2.7917e-02, 7.2696e-03, -1.168e-03, 1.044e-04, -3.8824e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482844B2/embodiment-8")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

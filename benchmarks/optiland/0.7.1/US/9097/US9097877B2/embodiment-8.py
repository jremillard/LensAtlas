"""US9097877B2/embodiment-8: miniature camera lens, 5 elements, 2.94 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.94 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.073, None),  # 1: stop
    (1.938, 0.482, (1.542, 62.9)),
    (INF, 0.124, None),
    (19.266, 0.294, (1.544, 55.9)),
    (-28.194, 0.314, None),  # 5
    (-1.603, 0.536, (1.544, 55.9)),
    (-0.93, 0.05, None),
    (-2.824, 0.3, (1.634, 23.8)),
    (30.151, 0.235, None),
    (1.315, 0.519, (1.583, 30.2)),  # 10
    (0.95, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.449, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.9334, 7.145e-02, 4.0897e-02, -5.2942e-01, -9.8043e-01, 3.8295e+00, -1.0101e+00, -5.4552e+00),
    3: (1.0, -2.2135e-01, -3.3388e-01, -3.3395e-01, 1.9062e+00, -4.1868e+00, 2.2554e+00, 1.7976e+00),
    4: (50.0, -2.8589e-01, -6.0649e-01, -5.0799e-02, -5.4365e-01, 1.449e+00, -1.808e+00, 2.9826e+00),
    5: (-50.0, -7.7378e-02, -4.4545e-01, -1.6735e-03, 7.8956e-02, 1.1753e-01, -9.285e-02, -3.1654e-03),
    6: (-2.6605, 1.0682e-01, -1.0289e-01, -2.2289e-01, 1.1504e-01, 8.7674e-02, 4.7907e-02, -8.4203e-02),
    7: (-0.70224, -5.4137e-02, 9.7979e-02, -3.2463e-02, -1.3333e-02, -4.8608e-03, -6.8756e-04, 4.6229e-02),
    8: (-1.0, -5.4375e-01, -1.0649e-01, 1.572e-01, 8.9115e-02, 7.931e-03, -1.3119e-02, 1.1984e-03),
    9: (-50.0, -5.2749e-01, 2.0051e-01, 1.0421e-02, 2.2786e-02, 2.5493e-03, -7.5494e-03, 4.7325e-04),
    10: (-8.203, -1.7003e-01, -5.9896e-02, 1.1044e-01, -4.5839e-02, 6.2997e-03, 0.0, 0.0),
    11: (-4.5709, -8.3413e-02, 1.3913e-02, -7.4153e-04, -2.6314e-04, 1.9469e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9097877B2/embodiment-8")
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

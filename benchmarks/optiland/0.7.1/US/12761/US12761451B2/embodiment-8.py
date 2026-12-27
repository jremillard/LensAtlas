"""US12761451B2/embodiment-8: wide-angle lens, 6 elements, 1.46 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.46 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.8202, 0.425, (1.526, 60.2)),  # 1
    (0.8656, 0.517, None),
    (1.9754, 0.996, (1.65, 21.8)),
    (2.1894, 0.341, None),
    (INF, 0.005, None),  # 5: stop
    (3.0842, 0.619, (1.544, 56)),
    (-1.3553, 0.329, None),
    (INF, 0.328, None),
    (-1.897, 0.485, (1.544, 56)),
    (-2.8968, 0.055, None),  # 10
    (-0.9077, 0.3, (1.697, 16.3)),
    (-1.3349, 0.03, None),
    (1.0909, 1.244, (1.544, 56)),
    (-50.0, 0.55, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.283, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.18375, -5.2404231e-02, 1.8651347e-02, -2.6986556e-03, 1.5837543e-04, 0.0, 0.0, 0.0),
    2: (-0.970246, -1.2818921e-01, -6.095705e-02, 7.2467951e-02, -5.4799151e-03, -3.9260634e-03, 0.0, 0.0),
    3: (-4.85057, 5.3414486e-02, -7.9009092e-02, 9.3142133e-02, -4.7460041e-02, 5.8021578e-03, 0.0, 0.0),
    4: (-18.2822, 3.6330705e-01, -2.0124062e-02, 2.6990107e-01, -1.2637735e+00, 2.864366e+00, 0.0, 0.0),
    6: (-34.2975, 1.9161318e-01, -1.3170214e-01, -1.9497233e+00, 1.765101e+01, -6.2795122e+01, 8.2040718e+01, 0.0),
    7: (-13.9205, -6.9481419e-01, 2.1069979e+00, -6.5532656e+00, 1.4274433e+01, -1.8659464e+01, 1.0852647e+01, 0.0),
    9: (1.0, -1.7168085e-01, 7.9027663e-01, -1.8257423e+00, 3.0573678e+00, -3.068298e+00, 1.2193688e+00, 0.0),
    10: (1.0, -1.0209467e+00, 3.9497143e+00, -1.0706878e+01, 1.6873888e+01, -1.4479863e+01, 6.1638369e+00, -9.8614356e-01),
    11: (-0.741884, 8.9646384e-01, -6.7490462e-01, -2.4821865e+00, 6.9202347e+00, -7.2654714e+00, 3.5394877e+00, -6.6306344e-01),
    12: (-0.617502, 8.8297038e-01, -1.643246e+00, 1.8160082e+00, -1.2042143e+00, 4.7584743e-01, -1.0281669e-01, 9.2905543e-03),
    13: (-1.09497, -2.6981677e-01, 1.4313579e-01, -5.2493628e-02, 1.2146927e-02, -1.6804092e-03, 1.2714214e-04, -4.0449629e-06),
    14: (1.0, 3.2375958e-02, -1.6899688e-02, 5.1005817e-03, -1.3295757e-03, 2.5085638e-04, -2.6781722e-05, 1.1549023e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12761451B2/embodiment-8")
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

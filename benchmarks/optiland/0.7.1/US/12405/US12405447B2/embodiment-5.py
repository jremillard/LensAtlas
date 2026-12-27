"""US12405447B2/embodiment-5: wide-angle lens, 7 elements, 2.26 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.26 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.5974, 0.849, (1.734, 51.5)),  # 1
    (2.9222, 3.151, None),
    (-4.0484, 1.237, (1.534, 55.9)),
    (-7.5496, 1.966, None),
    (INF, 0.201, None),  # 5: stop
    (-9.8962, 0.52, (1.54, 59.7)),
    (-14.1059, 0.09, None),
    (3.3622, 1.33, (1.534, 55.9)),
    (-6.4398, 0.121, None),
    (INF, 0.682, None),  # 10
    (5.9474, 1.797, (1.729, 54.7)),
    (-5.1198, 0.13, None),
    (-4.3007, 0.5, (1.946, 17.9)),
    (9.7101, 0.288, None),
    (9.1562, 0.518, (1.566, 37.4)),  # 15
    (139.6168, 1.5, None),
    (INF, 0.7, (1.516, 64.1)),
    (INF, 0.625, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-0.5841489, 1.86569085e-02, -1.55654831e-03, 1.02079534e-04, 5.30015578e-06, -3.78857038e-06, 7.48974743e-07, -8.35944006e-08, 5.1006072e-09, -1.20097129e-10),
    4: (6.417766, 2.66831517e-02, -2.25800847e-03, 2.73850756e-03, -2.62519613e-03, 1.69322259e-03, -6.82019036e-04, 1.66603188e-04, -2.2597156e-05, 1.31006012e-06),
    6: (-5.931934, 3.03955864e-02, -1.72095324e-02, 5.89037817e-03, 4.06820871e-05, -2.07443638e-03, 1.69177283e-03, -6.56282965e-04, 1.22595803e-04, -8.32781987e-06),
    7: (22.20331, 7.35720265e-03, -1.8856664e-02, 1.07038044e-02, -7.93164781e-04, -3.18715142e-03, 2.47908061e-03, -8.78982359e-04, 1.53709565e-04, -1.04975419e-05),
    8: (-17.40174, 3.69173351e-02, -4.24222279e-02, 3.43703655e-02, -2.02133162e-02, 8.50988065e-03, -2.42323136e-03, 4.38458674e-04, -4.54338502e-05, 2.04890846e-06),
    9: (6.732848, 2.60987349e-03, 5.69747785e-04, -1.37551764e-03, 1.26287878e-03, -6.4703653e-04, 2.38287252e-04, -5.70101569e-05, 7.68911185e-06, -4.470877e-07),
    11: (-0.08028176, -4.06484676e-04, 3.49767146e-04, -7.13121837e-04, 4.43815741e-04, -1.11636149e-04, 6.69397602e-06, 3.24529399e-06, -8.00700431e-07, 5.46670112e-08),
    12: (0.061411, -1.74661174e-03, 1.33343386e-02, -1.84142213e-02, 1.13035534e-02, -3.83734245e-03, 7.4205715e-04, -6.78697401e-05, -2.98887362e-07, 3.8115616e-07),
    13: (0.01915784, -4.60318343e-03, 1.75449907e-02, -2.17931541e-02, 1.42574006e-02, -5.79761085e-03, 1.54496672e-03, -2.62949797e-04, 2.55264567e-05, -1.04291646e-06),
    14: (8.153407, 9.11828753e-04, -5.05429525e-03, 6.51057112e-03, -3.59625367e-03, 1.09102028e-03, -1.86543415e-04, 1.64546654e-05, -6.06435814e-07, 1.04216332e-08),
    15: (15.03293, 7.23969289e-03, -2.82789933e-02, 2.03667333e-02, -9.89452197e-03, 3.43311238e-03, -8.72786168e-04, 1.54773608e-04, -1.65807278e-05, 7.80556738e-07),
    16: (-90.0, 1.38179497e-02, -1.3859872e-02, 6.71736803e-03, -2.38128183e-03, 6.42007568e-04, -1.33030806e-04, 2.01802333e-05, -1.86992822e-06, 7.47881862e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12405447B2/embodiment-5")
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

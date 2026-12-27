"""US12271053B2/embodiment-2: wide-angle lens, 4 elements, 2.28 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.28 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (-18.9195, 1.184, (1.656, 18.4)),  # 1
    (1.9918, 1.501, None),
    (INF, 0.319, None),
    (2.7801, 1.184, (1.656, 18.4)),
    (-5.3238, -0.132, None),  # 5
    (INF, 0.89, None),  # 6: stop
    (-3.0755, 1.158, (1.656, 18.4)),
    (-1.9182, -0.166, None),
    (INF, 0.216, None),
    (10.6704, 0.957, (1.535, 56)),  # 10
    (7.3434, 1.4, None),
    (INF, 0.7, (1.508, 64.2)),
    (INF, 0.91, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (-81.8008, 7.46364138e-03, 2.35777084e-05, -6.98797457e-04, 2.68514315e-04, -5.59390856e-05, 7.13315623e-06, -5.52817999e-07, 2.38922827e-08, -4.41469472e-10, 0.0),
    2: (-0.773013, -2.31872065e-02, 2.46352244e-01, -5.77601713e-01, 8.4027748e-01, -7.82510644e-01, 4.7514708e-01, -1.87130007e-01, 4.60723951e-02, -6.44702207e-03, 3.91572286e-04),
    4: (-2.08794, 1.03964429e-02, -3.58459757e-02, 1.08764902e-01, -1.90155204e-01, 1.76856055e-01, -9.00198857e-02, 2.25591025e-02, -2.13961031e-03, 0.0, 0.0),
    5: (12.1947, 1.54612083e-02, -1.01253746e-01, 3.31030936e-01, -6.20022995e-01, 6.58092437e-01, -3.94932174e-01, 1.22961896e-01, -1.50222258e-02, 0.0, 0.0),
    7: (-1.81343, -3.92999387e-02, 3.19679257e-02, -9.34853474e-02, 1.11e-01, -6.80853613e-02, 1.92084766e-02, -1.65692713e-03, 0.0, 0.0, 0.0),
    8: (-4.06092, -2.69845602e-02, -8.93117587e-03, 3.02502483e-02, -2.75e-02, 1.34707809e-02, -3.23758994e-03, 3.06186338e-04, 0.0, 0.0, 0.0),
    10: (-28.2143, -3.07141779e-03, 1.06628179e-02, -9.21266828e-03, 5.89e-03, -2.14276795e-03, 4.4399625e-04, -4.89670037e-05, 2.20749328e-06, 0.0, 0.0),
    11: (3.61394, -3.2480988e-02, -7.10437866e-03, 2.89452139e-02, -2.72e-02, 1.42436309e-02, -4.49681473e-03, 8.45986568e-04, -8.70548238e-05, 3.75517386e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12271053B2/embodiment-2")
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

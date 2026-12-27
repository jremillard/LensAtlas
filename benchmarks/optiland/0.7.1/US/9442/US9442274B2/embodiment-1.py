"""US9442274B2/embodiment-1: miniature camera lens, 6 elements, 4.01 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.01 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.244, None),  # 1: stop
    (2.025, 0.616, (1.544, 55.9)),
    (157.158, 0.118, None),
    (3.176, 0.292, (1.65, 21.4)),
    (1.859, 0.576, None),  # 5
    (43.655, 0.278, (1.535, 55.7)),
    (-3.873, 0.196, None),
    (-1.153, 0.482, (1.544, 55.9)),
    (-1.377, 0.05, None),
    (-5.709, 0.349, (1.64, 23.3)),  # 10
    (-20.948, 0.05, None),
    (1.401, 0.8, (1.544, 55.9)),
    (1.38, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.839, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.94815, -2.2951e-02, 2.2564e-02, -8.0335e-02, 7.9651e-02, -3.8137e-02, -9.56e-04, 0.0),
    3: (-1.0, -6.0032e-02, 3.2957e-02, 4.8636e-02, -1.5823e-01, 1.1429e-01, -3.0549e-02, 0.0),
    4: (-1.0, -1.5085e-01, 1.0162e-01, 5.1027e-02, -2.2253e-01, 1.6797e-01, -3.7803e-02, 1.9329e-03),
    5: (-4.1393, -4.6188e-02, 4.4825e-02, 6.7158e-02, -1.9538e-01, 1.5336e-01, -4.4335e-02, 5.615e-03),
    6: (-1.0, -7.0437e-02, -1.293e-01, 3.3448e-01, -6.2648e-01, 4.7669e-01, -1.2847e-01, 0.0),
    7: (1.0, 3.5278e-02, -1.1281e-01, 2.0997e-01, -3.183e-01, 2.1785e-01, -5.8816e-02, 0.0),
    8: (-5.1888, -4.8174e-02, 1.1664e-01, -4.0743e-02, 5.4138e-03, -1.3382e-03, 3.4642e-04, -9.2453e-04),
    9: (-1.3152, -2.5599e-02, 1.142e-01, -1.5067e-01, 1.3205e-01, -5.7848e-02, 1.1908e-02, 7.1724e-06),
    10: (-9.7469, 2.5593e-02, -2.333e-02, 7.8411e-03, -1.3612e-03, 1.4495e-04, -6.5429e-05, 0.0),
    11: (1.8346, -8.2265e-03, -1.3635e-02, 9.4654e-03, -2.8654e-03, 5.6722e-04, -9.0844e-05, 3.0208e-08),
    12: (-5.6673, -5.5558e-02, -1.5016e-02, 1.189e-02, -2.5316e-03, 2.408e-04, -9.0214e-06, 1.5358e-07),
    13: (-3.7975, -5.6705e-02, 8.2426e-03, -6.3618e-04, -9.8906e-05, 2.8684e-05, -3.0826e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9442274B2/embodiment-1")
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

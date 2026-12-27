"""US12298479B2/embodiment-7: wide-angle lens, 6 elements, 1.05 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.05 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.453, 0.324, (1.545, 55.912)),  # 1
    (6.631, 0.177, None),
    (1.457, 0.3, (1.636, 23.785)),
    (1.238, 0.383, None),
    (INF, 0.056, None),  # 5: stop
    (3.723, 0.469, (1.545, 55.912)),
    (-1.01, 0.173, None),
    (-7.123, 0.454, (1.545, 55.912)),
    (-7.096, 0.1, None),
    (257.175, 0.22, (1.661, 20.412)),  # 10
    (8.333, 0.203, None),
    (0.709, 0.43, (1.535, 55.796)),
    (1.605, 0.371, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.324, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-43.588, 1.1481e+00, -3.1065e+00, 5.0788e+00, -5.4233e+00, 3.8959e+00, -1.8653e+00, 5.6974e-01, -1.0023e-01, 7.7239e-03),
    2: (53.264, 4.3605e+00, -1.227e+01, -4.1129e-01, 8.117e+01, -1.8903e+02, 1.799e+02, -6.3974e+01, 0.0, 0.0),
    3: (1.5447, 2.2316e+00, -1.0968e+01, 3.6379e+01, -2.7676e+01, -5.0976e+02, 3.2516e+03, -9.038e+03, 1.1948e+04, -6.0943e+03),
    4: (2.9836, 1.0026e+00, 1.8526e+00, -6.7954e+01, 8.3902e+02, -4.4027e+03, 1.1025e+04, -1.1295e+04, 0.0, 0.0),
    6: (61.708, -1.8523e-01, 3.5233e+00, -7.9132e+01, 9.5177e+02, -6.5959e+03, 2.4159e+04, -3.7315e+04, 0.0, 0.0),
    7: (0.44323, 2.4128e-01, 2.0448e+00, -3.0881e+01, 2.1439e+02, -7.8755e+02, 1.5299e+03, -1.2119e+03, 0.0, 0.0),
    8: (23.102, -2.3922e-02, 2.4759e+00, -1.7542e+01, 5.1373e+01, -4.2321e+01, -1.4953e+02, 4.2666e+02, -3.92e+02, 1.1532e+02),
    9: (70.67, -5.6804e+00, 4.0819e+01, -2.2283e+02, 9.4812e+02, -2.9495e+03, 6.2118e+03, -8.246e+03, 6.1762e+03, -1.9757e+03),
    10: (57.384, -7.1876e+00, 3.827e+01, -9.3057e+01, 5.4207e+01, 2.9904e+02, -9.2151e+02, 1.2397e+03, -8.4626e+02, 2.3725e+02),
    11: (52.308, -3.2394e+00, 1.3794e+01, -2.8015e+01, 2.9737e+01, -1.0947e+01, -1.0217e+01, 1.4238e+01, -6.6303e+00, 1.1392e+00),
    12: (-2.3786, -2.5437e-01, 3.7477e-01, -1.3569e+00, 2.7659e+00, -3.0873e+00, 1.9746e+00, -7.2237e-01, 1.4075e-01, -1.1344e-02),
    13: (-1.3158, 7.7658e-01, -2.8019e+00, 4.5927e+00, -4.6096e+00, 2.9946e+00, -1.2621e+00, 3.3179e-01, -4.9227e-02, 3.1371e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12298479B2/embodiment-7")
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

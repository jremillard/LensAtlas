"""US8542448B2/table-9: miniature camera lens, 5 elements, 7.85 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.85 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (4.8213, 0.8458, (1.68986, 53.2)),
    (-38.6695, 0.3755, None),
    (-14.6754, 0.6498, (1.63171, 23.3)),
    (8.2683, 0.5636, None),  # 5
    (6.8131, 0.7726, (1.68986, 53.2)),
    (11.3242, 1.4799, None),
    (-30.5361, 1.1526, (1.53112, 55.4)),
    (-1.7386, 0.1, None),
    (7.6734, 0.6508, (1.50956, 56.5)),  # 10
    (1.2829, 1.321, None),
    (INF, 0.3, (1.51825, 64.1)),
    (INF, 1.4384, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (2.646966, -5.5017647e-04, -6.8833106e-03, -4.5247037e-03, 7.7163825e-03, -7.8433747e-03, 1.0132531e-03, 2.1028385e-03, -9.438022e-04),
    3: (49.970344, 1.6139535e-03, -1.2693694e-02, 2.7263837e-03, 7.0783232e-05, 1.0550576e-03, -9.5987235e-04, -8.1684998e-04, 3.8774723e-04),
    4: (16.46429, -1.3445563e-03, 2.9296634e-04, -3.1935149e-03, 8.4609496e-03, 2.8301802e-03, -4.6626665e-03, -5.8150984e-04, 7.5865701e-04),
    5: (3.8456773, 3.8751712e-03, -2.5697336e-02, 1.6867235e-02, 3.8646233e-03, -1.2664045e-03, -2.3107217e-03, 5.4549288e-04, 4.7340874e-05),
    6: (-73.790775, 4.4620556e-03, -8.7305846e-03, -4.7303103e-03, 1.5778465e-03, 2.8246002e-04, -5.6133714e-05, 4.2694887e-04, -1.6074689e-04),
    7: (-141.10522, 2.4118786e-03, -1.6737707e-02, 2.3551103e-03, -8.2249076e-04, 3.5842203e-04, 3.4488705e-05, 3.0920941e-06, 2.2507795e-05),
    8: (76.743982, 7.8253312e-03, -1.5097634e-02, 6.6405666e-03, 4.2045097e-04, -8.2840305e-04, -7.2437345e-05, 7.379528e-05, -5.4170372e-06),
    9: (-6.7663862, -3.2573192e-02, 7.136741e-03, 1.4801029e-03, 9.9575764e-04, -4.5473321e-04, 3.9704808e-05, -4.6061678e-06, 8.8754797e-07),
    10: (-80.872803, -4.9336909e-02, 7.1530365e-03, -1.8864091e-04, -1.527007e-04, 1.6927776e-04, -2.6747389e-06, -1.0910889e-05, 1.2662132e-06),
    11: (-4.4972524, -4.6208757e-02, 9.1010043e-03, -1.7382719e-03, 8.8775751e-04, -3.0061749e-04, 2.7408925e-05, 3.5715602e-06, -6.1424842e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8542448B2/table-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

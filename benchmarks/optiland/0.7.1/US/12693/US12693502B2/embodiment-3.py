"""US12693502B2/embodiment-3: miniature camera lens, 8 elements, 5.45 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 5.45 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.8948, 0.8, (1.665, 54.7)),  # 1
    (4.2199, 3.082, None),
    (8.9397, 1.662, (1.72, 50.4)),
    (-26.5653, 0.96, None),
    (INF, -0.24, None),  # 5
    (5.236, 0.462, (1.544, 56)),
    (6.5838, 0.526, None),
    (INF, 0.186, None),  # 8: stop
    (113.3765, 0.2, (1.614, 25.6)),
    (4.4346, 0.255, None),  # 10
    (INF, -0.218, None),
    (4.4583, 1.036, (1.544, 56)),
    (-5.9061, 0.703, None),
    (-19.2308, 0.558, (1.587, 28.3)),
    (429.9565, 0.606, None),  # 15
    (5.9522, 1.234, (1.544, 56)),
    (-24.5689, 1.414, None),
    (9.5152, 0.641, (1.587, 28.3)),
    (2.3808, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    6: (0.0, -7.9512889e-03, -9.2392284e-04, 2.7388863e-04, 1.2740681e-05, -1.5394164e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.1552963e-02, -1.8064476e-03, 8.0791628e-04, -6.7050518e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.7569587e-02, 3.3407025e-02, -4.149016e-02, 2.941969e-02, -1.0963327e-02, 1.3251688e-03, 3.3597213e-04, -8.8608658e-05, 0.0, 0.0, 0.0, 0.0),
    10: (3.35884, -7.7698808e-02, 1.0118293e-01, -1.1840109e-01, 8.759225e-02, -4.0639276e-02, 1.1351005e-02, -1.7355675e-03, 1.1047513e-04, 0.0, 0.0, 0.0, 0.0),
    12: (-20.7272, -2.0195594e-02, 6.1220453e-02, -7.2245315e-02, 5.1543056e-02, -2.284334e-02, 6.1430434e-03, -9.1883007e-04, 5.8580528e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-1.0, -1.6110673e-02, 2.7463106e-03, -1.0887513e-04, -3.4129875e-04, 2.0993522e-04, -4.2897222e-05, 2.0136697e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -4.0051596e-02, 1.1865053e-02, -6.819065e-03, 3.9727489e-03, -1.5728842e-03, 3.6544119e-04, -4.4319138e-05, 2.0896083e-06, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -4.3182937e-02, 1.1683353e-02, -4.0019737e-03, 1.2766292e-03, -2.263489e-04, -5.9305878e-07, 7.9500017e-06, -1.218077e-06, 5.7443397e-08, 0.0, 0.0, 0.0),
    16: (0.0, -1.7376368e-02, 3.8129456e-03, -2.5856912e-03, 1.2866582e-03, -4.3232101e-04, 9.6345736e-05, -1.4126272e-05, 1.3036975e-06, -6.9418836e-08, 1.8169557e-09, -1.584689e-11, 0.0),
    17: (0.0, -1.3406676e-03, -2.4252243e-04, 1.3710136e-04, -3.5901183e-04, 1.971743e-04, -5.7294748e-05, 1.0200357e-05, -1.1525145e-06, 8.0675202e-08, -3.1856661e-09, 5.4224974e-11, 0.0),
    18: (0.0, -7.0480215e-02, 1.4487039e-02, -2.0982539e-03, 1.7096657e-04, -5.5810061e-05, 3.0524955e-05, -8.1548136e-06, 1.2210308e-06, -1.099497e-07, 5.9406963e-09, -1.7813687e-10, 2.2868606e-12),
    19: (-1.0, -7.5445915e-02, 2.1527187e-02, -5.110811e-03, 9.3087217e-04, -1.2875658e-04, 1.3415759e-05, -1.0397957e-06, 5.8712882e-08, -2.3339889e-09, 6.1626041e-11, -9.6693866e-13, 6.8074132e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693502B2/embodiment-3")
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

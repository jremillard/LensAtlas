"""US8542448B2/table-11: miniature camera lens, 5 elements, 3.64 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.64 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (2.2332, 0.5734, (1.53339, 55.9)),
    (-7.6772, 0.1, None),
    (6.907, 0.4, (1.63351, 23.6)),
    (2.0027, 0.3353, None),  # 5
    (3.6082, 0.5503, (1.53339, 55.9)),
    (6.4731, 0.4503, None),
    (-7.3699, 0.788, (1.53339, 55.9)),
    (-1.0668, 0.1, None),
    (1.6806, 0.4141, (1.53339, 55.9)),  # 10
    (0.6217, 0.6, None),
    (INF, 0.145, (1.51633, 64.1)),
    (INF, 0.4207, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (1.7225467, -2.2871883e-02, 1.4991957e-01, -7.1526603e-01, 9.7269252e-01, 4.5967845e-01, -3.0311879e+00, 3.2859603e+00, -1.2141624e+00),
    3: (0.0, 3.8634354e-02, -4.5296378e-01, 1.1430204e+00, -1.9147638e+00, 2.615166e+00, -2.800895e+00, 1.7539036e+00, -4.6449968e-01),
    4: (0.0, 4.4405676e-02, -5.2454281e-01, 1.19751e+00, -2.0644832e+00, 3.6136654e+00, -4.4623276e+00, 2.8859846e+00, -7.217692e-01),
    5: (0.39148721, 4.0924355e-02, -4.2549258e-01, 6.7101148e-01, -6.2879148e-01, 7.4649891e-01, -8.4683039e-01, 4.9949302e-01, -1.0837182e-01),
    6: (-14.865722, -1.5914585e-02, 3.7287612e-02, -4.1391882e-01, 4.6825801e-01, 4.2658976e-01, -1.2737952e+00, 9.8860518e-01, -2.6666781e-01),
    7: (-225.00109, -2.1022896e-02, 2.2642402e-01, -5.909911e-01, 3.5594436e-01, 3.1331946e-01, -5.5465639e-01, 2.8013754e-01, -4.8072028e-02),
    8: (16.560866, -6.1653033e-02, 4.0367083e-01, -7.1702502e-01, 3.9129737e-01, 1.0391569e-01, -2.6262516e-01, 1.5675555e-01, -3.8502743e-02),
    9: (-10.228922, -3.4078359e-01, 2.783961e-01, -3.2616948e-02, -1.1374494e-01, -1.0576123e-02, 7.2748733e-02, -1.724825e-02, -2.3624352e-03),
    10: (-6.2728982, -2.1420953e-01, -8.5896798e-02, 1.0474134e-01, -1.899612e-02, 1.1241371e-02, -1.131697e-02, 3.7457747e-03, -4.1159358e-04),
    11: (-4.0054792, 2.5883967e-02, -2.9884739e-01, 2.6577511e-01, -4.639746e-02, -6.5310045e-02, 4.5990149e-02, -1.2108874e-02, 1.188371e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8542448B2/table-11")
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

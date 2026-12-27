"""US8922909B2/embodiment-6: miniature camera lens, 5 elements, 3.79 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.79 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (2.296, 0.369, (1.544, 55.9)),
    (-22.85, 0.015, None),
    (1.673, 0.24, (1.64, 23.3)),
    (1.138, 0.352, None),  # 5
    (32.76, 0.523, (1.544, 55.9)),
    (-2.516, 0.583, None),
    (-0.58, 0.326, (1.64, 23.3)),
    (-1.061, 0.03, None),
    (1.255, 1.105, (1.544, 55.9)),  # 10
    (2.695, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.4, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.25, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.635, 5.9321e-03, -8.2136e-03, 1.2927e-02, -8.7402e-02, 2.0052e-01, -1.7285e-01, 9.495e-06),
    3: (99.0, 8.1276e-02, 3.5592e-02, -6.1733e-02, -2.3238e-01, 3.0589e-01, -9.22e-02, 9.924e-06),
    4: (-10.833, 9.3298e-02, -2.2318e-02, -9.0064e-02, 5.9638e-03, -2.3832e-02, -7.6091e-02, 1.1385e-01),
    5: (-5.0808, 7.751e-02, 1.4119e-02, -4.1802e-01, 1.5187e+00, -2.9333e+00, 2.7144e+00, -9.5604e-01),
    6: (99.0, -5.4548e-02, -4.269e-03, -1.9518e-02, -2.5664e-03, -8.9097e-03, 3.0856e-01, -2.1561e-01),
    7: (3.5317, 1.3753e-02, -1.6163e-01, 4.3468e-01, -6.8355e-01, 6.1773e-01, -2.3532e-01, 4.527e-02),
    8: (-3.3743, -2.4349e-01, 2.4358e-01, -2.0294e-02, -3.7686e-02, 3.0533e-03, 2.0505e-02, -1.137e-02),
    9: (-0.78765, 8.84e-02, 2.2706e-03, 3.4706e-02, -6.4866e-04, -4.3675e-03, -1.7224e-03, 7.4275e-04),
    10: (-13.049, -1.0402e-01, 5.372e-02, -3.0916e-02, 1.0491e-02, -1.6075e-03, 8.1215e-05, 1.1731e-06),
    11: (-12.105, -5.2856e-02, 1.3679e-02, -4.1391e-03, 5.5842e-04, 1.093e-05, -1.1296e-05, 7.765e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922909B2/embodiment-6")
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

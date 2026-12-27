"""US10310229B2/embodiment-9: miniature camera lens, 6 elements, 4.02 mm, f/2.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.02 / 2.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.832, 0.239, (1.534, 55.9)),  # 1
    (1.808, 0.098, None),
    (1.621, 0.53, (1.544, 55.9)),
    (-15.309, -0.04, None),
    (INF, 0.092, None),  # 5: stop
    (7.96, 0.375, (1.661, 20.3)),
    (2.329, 0.436, None),
    (34.518, 0.324, (1.642, 22.5)),
    (36.318, 0.373, None),
    (-20.403, 0.246, (1.66, 20.3)),  # 10
    (-366.382, 0.245, None),
    (1.753, 0.783, (1.534, 55.9)),
    (1.52, 0.32, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.543, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1929, -4.9173e-02, -6.269e-04, -4.4731e-02, 4.5575e-02, -1.5043e-02, 1.1884e-03, 0.0),
    2: (-4.0744, -7.4492e-02, -4.4999e-02, 6.0848e-02, 1.2947e-02, -2.9339e-02, 8.5054e-03, 0.0),
    3: (-1.6236, -4.2457e-02, -1.6475e-02, 4.3495e-02, 4.679e-03, -1.9276e-02, 9.2983e-04, 0.0),
    4: (-90.0, -7.8175e-02, 1.5251e-01, -2.2876e-01, 1.842e-01, -7.3932e-02, 7.9187e-03, 0.0),
    6: (0.83966, -7.8257e-02, 2.4331e-01, -3.0753e-01, 2.6807e-01, -1.3855e-01, 3.7143e-02, 0.0),
    7: (-10.806, 8.3906e-02, 3.3473e-02, 8.0628e-03, -2.7895e-02, 1.4662e-02, 2.2539e-02, 0.0),
    8: (-77.796, -9.4184e-02, -1.2722e-01, 4.8865e-01, -9.345e-01, 9.7287e-01, -4.9482e-01, 8.5564e-02),
    9: (20.0, -5.6943e-02, -1.8585e-01, 3.7387e-01, -4.2302e-01, 2.575e-01, -6.1456e-02, 0.0),
    10: (-6.6081, 8.2623e-02, -2.7127e-01, 5.1875e-01, -9.3058e-01, 9.227e-01, -4.792e-01, 9.8871e-02),
    11: (-1.0, -1.6761e-01, 3.6797e-01, -5.4746e-01, 4.3047e-01, -1.9846e-01, 4.842e-02, -4.6354e-03),
    12: (-14.372, -1.5638e-01, 5.5642e-02, -2.6745e-03, -3.4016e-03, 1.0114e-03, -1.1746e-04, 5.0633e-06),
    13: (-5.0526, -9.454e-02, 3.7738e-02, -1.1707e-02, 2.2384e-03, -2.3661e-04, 1.0349e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310229B2/embodiment-9")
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

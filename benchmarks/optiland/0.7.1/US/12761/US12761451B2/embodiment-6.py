"""US12761451B2/embodiment-6: wide-angle lens, 6 elements, 1.49 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.49 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.3199, 0.594, (1.511, 56.8)),  # 1
    (0.9814, 0.935, None),
    (INF, -0.244, None),
    (2.4999, 1.395, (1.669, 19.5)),
    (4.8298, 0.077, None),  # 5
    (INF, 0.087, None),  # 6: stop
    (4.787, 0.776, (1.515, 56.4)),
    (63.5432, 0.084, None),
    (INF, -0.005, None),
    (2.0653, 0.848, (1.544, 56)),  # 10
    (-1.8507, 0.171, None),
    (-0.7224, 0.414, (1.697, 16.3)),
    (-1.1972, 0.03, None),
    (1.1334, 0.797, (1.544, 56)),
    (2.2074, 0.45, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.196, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.29916, -1.1362919e-02, 3.9152612e-03, -4.2715818e-04, 2.0783468e-05, 0.0, 0.0, 0.0),
    2: (-0.788764, -7.1039999e-02, 5.829403e-03, -2.5435865e-02, 2.0975046e-02, -3.8553267e-03, 0.0, 0.0),
    4: (-11.6424, 7.2534165e-02, -8.4142564e-02, 5.6977154e-02, -1.6009831e-02, 1.0796869e-03, 0.0, 0.0),
    5: (-55.3526, 1.9766895e-01, -9.6518569e-02, 1.103853e+00, -3.6650594e+00, 4.8207896e+00, 0.0, 0.0),
    7: (-54.2939, 1.9184989e-01, -9.9729927e-02, 8.1274282e-01, -2.7979665e+00, 4.3661663e+00, -2.5262077e+00, 0.0),
    8: (-90.0, -5.802508e-01, 1.4201468e+00, -2.3965819e+00, 2.9110951e+00, -2.278681e+00, 8.4859511e-01, 0.0),
    10: (-38.0158, -1.1919122e-01, 5.7902626e-03, 4.4314222e-01, -6.7282183e-01, 4.1902574e-01, -9.8654841e-02, 0.0),
    11: (-6.79396, -3.2058223e-01, 8.5425655e-01, -1.8809795e+00, 2.4736944e+00, -1.8641347e+00, 7.4630021e-01, -1.2006349e-01),
    12: (-0.944801, 8.1154119e-01, -6.945171e-01, 8.6997894e-02, 6.0589242e-01, -8.196111e-01, 4.5289542e-01, -9.2095144e-02),
    13: (-0.681571, 3.812916e-01, -2.8920302e-01, 3.0269458e-01, -2.8178475e-01, 1.5193694e-01, -4.0394314e-02, 4.135167e-03),
    14: (-1.10397, -2.1713706e-01, 1.2785922e-01, -6.4823048e-02, 1.9533462e-02, -3.2533591e-03, 2.830564e-04, -1.0176116e-05),
    15: (-1.9571, -4.0252463e-02, 1.509197e-02, -1.1772422e-02, 5.0906481e-03, -1.1297834e-03, 1.2219936e-04, -5.1130955e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12761451B2/embodiment-6")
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

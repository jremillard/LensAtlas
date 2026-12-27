"""US9625677B2/embodiment-4: miniature camera lens, 5 elements, 3.056 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.056 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.27107, 0.364297, (1.565, 54.5)),  # 1
    (5.73656, 0.048781, None),
    (INF, 0.408157, None),  # 3: stop
    (-28.3949, 0.40763, (1.565, 58)),
    (-57.1976, 0.090027, None),  # 5
    (4.65897, 0.299482, (1.65, 21.4)),
    (4.23908, 0.127693, None),
    (-7.68506, 1.726554, (1.565, 58)),
    (-1.10695, 0.05, None),
    (1.79945, 0.614772, (1.583, 30.2)),  # 10
    (0.75326, 0.9, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.16693, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.281548, 3.02092e-02, 8.92477e-03, -4.08576e-02, 6.02123e-02, -5.39983e-02, 9.59441e-03),
    2: (-31.904582, 1.70188e-02, -1.8077e-02, -3.24113e-02, 5.67272e-02, -8.2874e-02, 3.06504e-02),
    4: (50.0, -2.89436e-02, -5.15834e-02, 1.2056e-02, -5.11372e-02, 5.4798e-02, -4.82572e-02),
    5: (50.0, -1.17775e-01, 6.25544e-03, -2.37285e-02, -5.18628e-02, 6.27727e-02, -3.26909e-02),
    6: (-44.254216, -1.71796e-01, 7.73545e-03, -7.1363e-02, 4.36217e-03, 2.98921e-02, -2.32631e-02),
    7: (-50.0, -5.06515e-02, -3.4626e-02, 1.523e-02, 2.94236e-03, -3.83877e-03, 8.4136e-04),
    8: (-50.0, -1.87607e-02, 4.39732e-03, 1.26958e-03, 1.23135e-04, -3.42516e-05, -8.60236e-06),
    9: (-1.102161, 5.51624e-02, -2.18381e-02, -1.13105e-04, 7.8604e-04, 2.04191e-04, -4.08117e-05),
    10: (-18.876443, -3.0693e-02, -3.75069e-03, 1.4025e-03, -2.27335e-04, 4.9491e-05, -6.3987e-06),
    11: (-3.6444, -3.15543e-02, 5.79988e-03, -7.15062e-04, 4.20025e-05, -5.30134e-07, -5.04786e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625677B2/embodiment-4")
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

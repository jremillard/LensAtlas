"""US8605367B2/table-16: miniature camera lens, 5 elements, 2.02 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.02 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (0.9694, 0.422, (1.544, 55.9)),
    (-1.94577, 0.074, None),
    (-2.14276, 0.23, (1.607, 26.6)),
    (1.93961, 0.11, None),  # 5
    (-41.6667, 0.23, (1.607, 26.6)),
    (-9.061, 0.069, None),
    (-2.57691, 0.333, (1.544, 55.9)),
    (-0.48959, 0.071, None),
    (26.6869, 0.24, (1.544, 55.9)),  # 10
    (0.49882, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.288, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.02928, 4.56223e-02, -1.34802e+00, 6.98202e+00, -5.56299e+01, -2.53397e+00, 0.0, 0.0),
    3: (-7.19179, -6.48788e-01, -5.56573e+00, 2.2402e+01, -8.60553e+01, 1.56329e+02, 0.0, 0.0),
    4: (-10.5752, -9.82703e-01, -4.47908e+00, 5.66662e+00, 4.80708e+01, 4.80671e+00, 0.0, 0.0),
    5: (-1.26181, -2.35388e-01, -3.27249e+00, 6.90037e+00, -3.06647e+01, 4.78919e+01, 0.0, 0.0),
    6: (-1.0, -2.30477e-01, -1.41763e+00, 2.08242e-01, -9.15961e+00, -1.56873e+01, 0.0, 0.0),
    7: (-90.0, -3.28324e-01, -1.20568e-01, 6.11105e-01, 4.46156e+00, 5.23448e+00, 0.0, 0.0),
    8: (16.3184, 2.27547e-01, -1.30821e-02, 4.25529e+01, -3.9088e+02, 1.70151e+03, -3.78314e+03, 3.37394e+03),
    9: (-3.56595, -2.18615e-01, 1.24248e+00, 1.80507e+01, -4.68216e+01, -3.13293e+01, 1.78742e+02, -1.34256e+02),
    10: (1.0, -1.87254e+00, 7.75672e+00, -1.80649e+01, 2.79381e+01, -2.76111e+01, 1.54082e+01, -3.75279e+00),
    11: (-6.43482, -1.23303e+00, 3.81229e+00, -8.6205e+00, 1.2814e+01, -1.20991e+01, 6.4994e+00, -1.50274e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605367B2/table-16")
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

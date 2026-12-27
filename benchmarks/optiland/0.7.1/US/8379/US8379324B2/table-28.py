"""US8379324B2/table-28: miniature camera lens, 5 elements, 4.52 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.52 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.66587, 0.695, (1.544, 55.9)),  # 1
    (-9.6314, 0.017, None),
    (INF, 0.111, None),  # 3: stop
    (-15.9558, 0.26, (1.633, 23.4)),
    (3.3632, 0.501, None),  # 5
    (-5.1858, 0.373, (1.633, 23.4)),
    (-7.2144, 0.611, None),
    (34.356, 0.821, (1.544, 55.9)),
    (-1.06782, 0.249, None),
    (-1.15474, 0.35, (1.535, 56.3)),  # 10
    (4.8309, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.278, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.705176, 1.77464e-02, 2.29635e-02, -4.4788e-02, 5.63473e-02, -3.40211e-02, 6.31528e-03, 0.0),
    2: (-1.0, 4.95414e-02, -3.95821e-02, 4.01476e-02, -3.82602e-02, 1.11513e-02, 2.86369e-03, 0.0),
    4: (264.902, 4.97176e-02, -6.2636e-03, -3.21105e-03, 7.98554e-02, -1.31953e-01, 8.41915e-02, 0.0),
    5: (-1.0, -1.28393e-02, 1.60346e-02, 3.02444e-02, -6.66269e-02, 4.80269e-02, 7.66567e-09, 0.0),
    6: (-55.7502, -2.71828e-01, 8.57194e-02, -1.22238e-01, 4.79552e-02, 3.72205e-02, 7.64028e-09, 0.0),
    7: (-1.0, -1.97287e-01, 1.02856e-01, -8.92083e-02, 6.54822e-02, -1.81216e-02, 7.8889e-03, 0.0),
    8: (200.0, -1.44461e-01, 5.63103e-02, 1.05429e-02, -1.70016e-02, 6.53248e-03, -1.32392e-03, -1.15024e-07),
    9: (-1.03629, 1.02012e-01, -4.14257e-02, 3.494e-02, -1.19017e-02, 1.05322e-03, 4.18746e-05, 0.0),
    10: (-2.79849, 9.55319e-02, -4.22517e-02, 7.74576e-03, -6.54463e-04, 5.55113e-05, -3.58259e-06, 0.0),
    11: (-1.0, -2.53796e-02, -6.81526e-03, 1.61792e-03, -6.48162e-05, -2.87615e-05, -1.56491e-06, 7.98686e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8379324B2/table-28")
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

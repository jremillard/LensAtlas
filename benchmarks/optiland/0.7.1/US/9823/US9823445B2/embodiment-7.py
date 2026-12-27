"""US9823445B2/embodiment-7: wide-angle lens, 7 elements, 1.2 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.2 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.03, 1.142, (1.589, 61.3)),  # 1
    (3.203, 1.464, None),
    (-48.293, 0.665, (1.535, 55.8)),
    (1.482, 1.081, None),
    (-2.37, 0.65, (1.535, 55.8)),  # 5
    (-19.24, 0.05, None),
    (1.735, 1.067, (1.583, 30.2)),
    (5.859, 0.198, None),
    (INF, 0.12, None),  # 9: stop
    (1.786, 2.278, (1.535, 55.8)),  # 10
    (-0.635, 0.01, (1.514, 38.8)),
    (-0.657, 0.554, (1.639, 23.5)),
    (-1.635, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.947, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (90.0, -1.5619e-03, 7.929e-04, 0.0, 0.0, 0.0),
    4: (-0.24294, -5.7832e-02, -1.2954e-02, 0.0, 0.0, 0.0),
    5: (-14.078, -2.004e-01, 5.7923e-02, 0.0, 0.0, 0.0),
    6: (90.0, -1.4099e-01, 4.3205e-02, 0.0, 0.0, 0.0),
    7: (-1.8852, -4.5312e-02, 9.313e-03, 0.0, 0.0, 0.0),
    8: (-9.1468, -1.3549e-02, -7.7731e-03, 0.0, 0.0, 0.0),
    10: (-9.2084, 1.4538e-01, -3.9641e-01, 8.4939e-01, -8.0958e-01, 9.5934e-02),
    11: (-1.0632, -3.4661e-01, 1.2188e+00, -2.2544e+00, 1.7448e+00, -4.1609e-01),
    12: (-0.91394, -5.0672e-01, 1.5784e+00, -2.3823e+00, 1.6796e+00, -3.8207e-01),
    13: (-1.0221, -1.5244e-02, 9.1928e-02, -8.3744e-02, 3.7402e-02, -6.1638e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823445B2/embodiment-7")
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

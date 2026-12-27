"""US12019306B2/embodiment-4: wide-angle lens, 6 elements, 1.82 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.82 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.2208, 0.566, (1.545, 56.1)),  # 1
    (7.6691, 0.903, None),
    (1.4717, 0.376, (1.639, 23.5)),
    (2.1803, 0.301, None),
    (INF, -0.026, None),  # 5: stop
    (3.0558, 0.852, (1.544, 56)),
    (-2.1917, -0.149, None),
    (INF, 0.246, None),
    (-7.1241, 0.34, (1.686, 18.4)),
    (10.3347, 0.312, None),  # 10
    (7.3895, 0.904, (1.544, 56)),
    (-0.9279, 0.055, None),
    (2.081, 0.35, (1.639, 23.5)),
    (0.6864, 0.671, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-19.4992, 1.13457238e-01, -6.84725822e-02, 3.21395479e-02, -1.10927811e-02, 2.70660178e-03, -4.48749476e-04, 4.78266289e-05, -2.94684732e-06, 7.95352939e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 3.240136e-01, -2.52018993e-01, 1.92996584e-01, -1.15348005e-01, 4.04167884e-02, -4.87533563e-03, -1.08821542e-03, 2.77026847e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.643072, -9.70082053e-03, -5.61402321e-02, -6.28523572e-02, 1.04985528e-01, -6.43658054e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.10426796e-01, 1.80243845e-02, -1.93136425e-01, 1.25281768e+00, -1.92475494e+00, 1.21749484e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 3.36522188e-02, 5.00740667e-02, -9.81525432e-02, -1.01930737e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.47578, -2.8153471e-01, 2.42614739e-01, -4.56106253e-01, 1.7807714e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -4.01360987e-01, 2.14771946e-01, 4.63752721e-01, -3.62422298e+00, 8.02267518e+00, -9.46563691e+00, 4.504975e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.62478525e-01, 6.90152809e-02, 2.7753201e-01, -7.8618853e-01, 1.04214794e+00, -8.0465212e-01, 3.43980558e-01, -6.16225502e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-34.7365, 5.57000025e-02, -1.16167508e-01, 1.01929116e-01, -4.68231624e-02, 9.08104132e-03, 1.56775807e-03, -1.18593755e-03, 1.68717528e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-7.36469, -2.91221511e-02, 1.87066948e-01, -4.15518399e-01, 4.96219756e-01, -3.75051215e-01, 1.93706232e-01, -6.89752037e-02, 1.64694299e-02, -2.49474874e-03, 2.15299821e-04, -8.02899009e-06, 0.0, 0.0, 0.0),
    13: (-0.555604, -2.51492954e-01, 1.92791207e-01, -1.8433264e-01, 8.93093358e-02, 2.17077396e-02, -5.94750917e-02, 4.18580095e-02, -1.74966355e-02, 4.90943497e-03, -9.5203463e-04, 1.26303598e-04, -1.095838e-05, 5.60435608e-07, -1.28082275e-08),
    14: (-5.00011, -1.11897684e-01, 1.14501995e-01, -1.36870349e-01, 1.19714912e-01, -7.28152435e-02, 3.13871715e-02, -9.71601856e-03, 2.16209707e-03, -3.41969696e-04, 3.74156485e-05, -2.68566527e-06, 1.13539976e-07, -2.13896132e-09, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12019306B2/embodiment-4")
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

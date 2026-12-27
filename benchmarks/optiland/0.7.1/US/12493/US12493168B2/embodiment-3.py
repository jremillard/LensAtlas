"""US12493168B2/embodiment-3: miniature camera lens, 7 elements, 1.79 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1.79 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.7654, 1.11, (1.904, 31.4)),  # 1
    (6.0205, 4.173, None),
    (25.6376, 0.782, (1.85, 32.2)),
    (4.8011, 3.004, None),
    (-44.2033, 3.5, (1.639, 23.3)),  # 5
    (-6.6589, -1.3, None),
    (INF, 1.35, None),
    (INF, 8.83, (1.762, 40.1)),
    (INF, 0.432, None),
    (INF, -0.382, None),  # 10: stop
    (3.1826, 1.035, (1.54, 59.7)),
    (-4.3536, 0.463, None),
    (-1339.0325, 0.365, (1.669, 19.5)),
    (2.1545, 0.209, None),
    (4.2819, 1.015, (1.562, 44.6)),  # 15
    (-4.4374, 1.318, None),
    (-5.3676, 0.67, (1.614, 25.6)),
    (-42.8625, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.716, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    5: (97.5736, -5.332334e-04, -7.896912e-05, 1.799208e-06, -7.607276e-09, 1.345735e-10, -5.991538e-11, 0.0, 0.0, 0.0),
    6: (0.243147, 6.222909e-04, -7.286737e-05, 6.174445e-06, -2.797847e-07, 1.790042e-09, 4.987432e-10, 0.0, 0.0, 0.0),
    11: (-0.403455, 3.436805e-03, 5.625614e-05, 4.921472e-04, -3.067723e-04, 1.015669e-04, -1.128237e-05, -2.366013e-11, 3.527298e-13, 0.0),
    12: (-0.548941, 3.278697e-02, -1.265497e-02, 4.431935e-03, -9.676028e-04, 1.128722e-04, -5.509822e-06, 0.0, 0.0, 0.0),
    13: (-49280400000000000000000000000000.0, -1.800967e-02, -5.140022e-03, 1.040069e-02, -8.329216e-03, 3.631925e-03, -8.238366e-04, 7.441301e-05, 0.0, 0.0),
    14: (-0.0720448, -6.44132e-02, 1.581231e-02, 3.394802e-03, -9.999631e-03, 7.464074e-03, -3.200748e-03, 8.33489e-04, -1.222388e-04, 7.629394e-06),
    15: (-1.54656, -7.619203e-03, 1.636856e-03, 1.468763e-03, -1.507074e-03, 7.551572e-04, -2.480293e-04, 5.329316e-05, -4.879726e-06, 0.0),
    16: (0.0359354, -1.823861e-03, -2.069166e-03, 1.796267e-03, -8.726363e-04, 1.321564e-04, 1.029973e-04, -5.171388e-05, 7.565029e-06, 0.0),
    17: (4.77591, -1.301186e-02, -8.543902e-03, -1.186984e-03, 5.458328e-03, -4.047966e-03, 1.603541e-03, -3.67883e-04, 4.663691e-05, -2.56754e-06),
    18: (-7922670000000.0, -2.844908e-04, -1.216119e-02, 5.352252e-03, -1.444339e-03, 2.472642e-04, -2.42433e-05, 9.808222e-07, 2.464625e-08, -2.796694e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 11, 5: 13, 6: 15, 7: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12493168B2/embodiment-3")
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

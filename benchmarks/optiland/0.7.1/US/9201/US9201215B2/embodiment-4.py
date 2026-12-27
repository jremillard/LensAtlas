"""US9201215B2/embodiment-4: miniature camera lens, 5 elements, 3.74 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.74 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.257, None),  # 1: stop
    (1.373, 0.692, (1.565, 57.8)),
    (20.964, 0.04, None),
    (-6.758, 0.23, (1.634, 23.8)),
    (22.883, 0.428, None),  # 5
    (-9.128, 0.332, (1.633, 23.4)),
    (-24.533, 0.256, None),
    (-2.693, 0.337, (1.634, 23.8)),
    (-3.186, 0.092, None),
    (2.113, 0.876, (1.535, 55.7)),  # 10
    (1.552, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.392, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.077423, -3.7852e-02, 1.9335e-01, -8.6105e-01, 1.6943e+00, -1.7235e+00, 6.2686e-01, 0.0),
    3: (-4.3063, -7.1956e-02, -6.5808e-01, 2.7272e+00, -5.2494e+00, 4.9407e+00, -1.8501e+00, 0.0),
    4: (-14.03, 9.8409e-03, -2.5759e-01, 1.8726e+00, -4.1156e+00, 4.3475e+00, -1.7244e+00, 0.0),
    5: (-1.0, 9.147e-02, 2.0762e-01, -1.6492e-01, 2.3434e-01, -4.5728e-01, 5.8757e-01, 0.0),
    6: (-9.8388, -1.5901e-01, -2.0239e-01, -1.7362e+00, 1.0572e+01, -2.4693e+01, 2.6739e+01, -1.11e+01),
    7: (1.467, 1.2081e-01, -9.3433e-01, 7.7857e-01, 1.0331e+00, -2.9505e+00, 2.552e+00, -7.5282e-01),
    8: (-5.1866, 8.293e-01, -1.6623e+00, 1.621e+00, -1.06e+00, 4.2108e-01, -9.5558e-02, 1.3795e-02),
    9: (-0.86778, 4.5837e-01, -5.9122e-01, 3.0042e-01, -3.3003e-02, -3.2818e-02, 1.4473e-02, -1.8734e-03),
    10: (-1.1114, -3.2394e-01, 1.0214e-01, 8.0464e-03, -1.0688e-02, 1.895e-03, -1.3427e-05, -1.7768e-05),
    11: (-4.8537, -1.6137e-01, 9.8057e-02, -5.4238e-02, 2.0688e-02, -4.9406e-03, 6.4478e-04, -3.4456e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201215B2/embodiment-4")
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

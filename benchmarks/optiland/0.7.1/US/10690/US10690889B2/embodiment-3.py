"""US10690889B2/embodiment-3: miniature camera lens, 5 elements, 6.209 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.209 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2, None),  # 1: stop
    (-11.75232151, 1.487, (1.5441, 56.0637)),
    (-2.222219893, 0.159, None),
    (-2.177554354, 0.999, (1.66099, 20.3809)),
    (-2.442066392, 0.1, None),  # 5
    (3.667844409, 0.839, (1.5441, 56.0637)),
    (4.607507323, 0.256, None),
    (-26.21785173, 0.73, (1.66099, 20.3809)),
    (2.236975005, 0.669, None),
    (2.403368712, 1.5, (1.5441, 56.0637)),  # 10
    (20.94196511, 0.228, None),
    (INF, 0.15, (1.517, 64.13)),
    (INF, 2.887, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-79.39146, -1.465223e-02, 2.263234e-03, -7.233651e-04, 9.76714e-05),
    3: (0.0, 1.768331e-02, 9.173021e-03, -3.365912e-03, 5.085598e-04),
    4: (0.0, 1.531512e-02, 1.455119e-02, -4.592298e-03, 6.531089e-04),
    5: (0.0, 1.175377e-02, 7.498516e-03, -1.828378e-03, 2.083852e-04),
    6: (0.0, -8.179961e-03, 2.865687e-03, -3.658498e-04, -3.481358e-05),
    7: (0.0, 3.518529e-02, -2.923388e-02, 5.97419e-03, -4.490713e-04),
    8: (0.0, 6.214536e-02, -2.879569e-02, 5.962952e-03, -4.243846e-04),
    9: (0.0, -4.512325e-02, 7.944868e-03, -5.817546e-04, 5.10588e-05),
    10: (-1.301536, -2.374358e-02, 4.48874e-03, -9.384138e-04, 6.184391e-05),
    11: (87.32091, 7.838751e-03, -2.160798e-03, 1.255253e-04, -3.268125e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690889B2/embodiment-3")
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

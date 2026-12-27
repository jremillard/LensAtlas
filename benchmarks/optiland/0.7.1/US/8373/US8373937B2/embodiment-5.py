"""US8373937B2/embodiment-5: miniature camera lens, 2 elements, 2.98 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.98 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.85548, 0.684, (1.543, 56.5)),  # 1
    (1.95494, 0.093, None),
    (INF, 0.52, None),  # 3: stop
    (-1.93634, 0.9, (1.632, 23.4)),
    (-3.8148, 0.33, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.347, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.22685, 1.95825e-01, 3.04279e-01, -1.90985e-02, -8.31666e-01, 2.1603e+00, 0.0),
    2: (-35.5759, 6.47511e-01, -1.472e+00, 6.43013e+00, -1.35214e+01, 2.57298e+01, 0.0),
    4: (-9.60858, -6.45558e-01, -2.13476e-01, -1.62519e+01, 1.00677e+02, -2.27533e+02, 0.0),
    5: (-15.8493, -2.4501e-01, 2.65305e-01, -5.02538e-01, 1.56351e-01, 2.37133e-01, -1.73812e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8373937B2/embodiment-5")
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

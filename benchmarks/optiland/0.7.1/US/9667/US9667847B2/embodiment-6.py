"""US9667847B2/embodiment-6: miniature camera lens, 4 elements, 4.62 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.62 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.217, 0.823, (1.528, 55.7)),  # 1
    (-2.589, -0.094, None),
    (INF, 0.144, None),  # 3: stop
    (-4.044, 0.23, (1.621, 23.5)),
    (1.952, 1.567, None),  # 5
    (-2.037, 0.25, (1.621, 23.5)),
    (-1.655, 0.173, None),
    (-1.179, 0.3, (1.537, 55.9)),
    (-2.835, 0.3, None),
    (INF, 0.21, (1.51, 64.2)),  # 10
    (INF, 0.278, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.5682, 1.557e-01, 1.6252e-02, -2.1589e-01, 4.2254e-01, -3.643e-01, 7.304e-02),
    2: (-9.4488, -1.1962e-02, 1.5258e-01, -1.5872e-01, -2.7911e-01, 4.6506e-01, -1.916e-01),
    4: (-16.957, -1.1701e-02, 5.6359e-02, 1.4459e+00, -5.2508e+00, 7.1494e+00, -3.3942e+00),
    5: (1.1619, 6.6095e-02, -4.9373e-01, 5.5707e+00, -1.947e+01, 3.2232e+01, -1.957e+01),
    6: (0.32059, -3.2273e-01, -2.1129e-01, 1.582e+00, -6.9016e+00, 9.9166e+00, -4.2205e+00),
    7: (-18.009, -2.2646e-01, 1.1753e+00, -4.3243e+00, 6.1807e+00, -4.2357e+00, 1.2548e+00),
    8: (0.0085164, 1.2738e+00, -1.5777e+00, 4.8502e-01, 8.6293e-01, -9.0078e-01, 2.8385e-01),
    9: (-1.1926, 4.6532e-01, -7.4545e-01, 5.3366e-01, -2.0739e-01, 3.9e-02, -2.3421e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9667847B2/embodiment-6")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 9, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[8:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

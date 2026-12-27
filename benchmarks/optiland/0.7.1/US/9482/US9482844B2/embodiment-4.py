"""US9482844B2/embodiment-4: miniature camera lens, 5 elements, 3.54 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.54 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.295, None),  # 1: stop
    (1.379, 0.578, (1.544, 55.9)),
    (7.884, 0.056, None),
    (7.11, 0.21, (1.639, 23.5)),
    (2.484, 0.362, None),  # 5
    (11.995, 0.221, (1.639, 23.5)),
    (9.244, 0.269, None),
    (-4.442, 0.634, (1.544, 55.9)),
    (-1.152, 0.647, None),
    (-5.231, 0.3, (1.544, 55.9)),  # 10
    (1.703, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.235, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.7907, 1.8401e-01, -1.1637e-01, 4.2093e-01, -1.1588e+00, 1.6321e+00, -9.0736e-01, 0.0),
    3: (-99.0, -2.4812e-01, 5.3488e-01, 4.1687e-02, -1.7963e+00, 2.177e+00, -9.448e-01, 0.0),
    4: (-65.559, -4.1922e-01, 1.3387e+00, -1.712e+00, 7.2031e-01, -6.5375e-02, 0.0, 0.0),
    5: (-11.867, -1.2021e-01, 7.8242e-01, -9.6495e-01, 5.09e-01, 3.9254e-02, 0.0, 0.0),
    6: (-54.869, -3.8487e-01, 1.1435e-01, -1.7623e-01, 3.1621e-01, -5.6217e-02, 0.0, 0.0),
    7: (-99.0, -2.7814e-01, 9.0689e-02, -6.2309e-02, 7.6525e-02, 0.0, 0.0, 0.0),
    8: (3.709, -3.7294e-03, 1.0888e-01, -6.3506e-02, 1.683e-02, -2.0858e-03, 0.0, 0.0),
    9: (-2.6324, -5.504e-02, 2.2874e-02, 1.0025e-01, -7.4105e-02, 2.0243e-02, -2.2321e-03, 5.1274e-05),
    10: (3.4727, -2.1252e-01, 2.3571e-01, -1.6415e-01, 6.8454e-02, -1.5894e-02, 1.9128e-03, -9.3461e-05),
    11: (-12.377, -1.1298e-01, 7.7403e-02, -3.8424e-02, 1.1383e-02, -1.9876e-03, 1.8852e-04, -7.3872e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482844B2/embodiment-4")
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
# From surface 11, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

"""US9482844B2/embodiment-7: miniature camera lens, 5 elements, 3.44 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.44 / 2.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.26, None),  # 1: stop
    (1.218, 0.452, (1.544, 55.9)),
    (6.812, 0.054, None),
    (9.54, 0.235, (1.639, 23.5)),
    (2.506, 0.298, None),  # 5
    (10.274, 0.242, (1.639, 23.5)),
    (8.932, 0.376, None),
    (-5.359, 0.528, (1.544, 55.9)),
    (-1.202, 0.519, None),
    (-4.487, 0.3, (1.544, 55.9)),  # 10
    (1.659, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.216, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.612, 2.6037e-01, -2.0987e-01, 7.8515e-01, -2.3401e+00, 3.9429e+00, -2.7413e+00, 0.0),
    3: (-80.689, -2.2597e-01, 4.5349e-01, 5.9915e-01, -3.5241e+00, 4.6213e+00, -2.4808e+00, 0.0),
    4: (4.1044, -3.6566e-01, 1.2337e+00, -1.3176e+00, -2.2452e-01, 7.41e-01, 0.0, 0.0),
    5: (-1.7157, -1.0399e-01, 5.9844e-01, 1.7752e-01, -1.944e+00, 2.187e+00, 0.0, 0.0),
    6: (-48.917, -3.5073e-01, 1.324e-01, 2.0124e-01, -1.1827e+00, 2.839e+00, -2.1242e+00, 0.0),
    7: (-1.6766, -2.7484e-01, 1.8222e-01, -3.2545e-01, 4.2051e-01, -1.3897e-02, -1.1186e-01, 0.0),
    8: (8.0, 8.1778e-03, 6.6365e-02, -1.0852e-01, 8.0889e-02, -2.8617e-02, 3.9209e-03, 0.0),
    9: (-3.2627, -2.2924e-02, 3.8024e-03, 1.646e-01, -1.7589e-01, 7.8769e-02, -1.6936e-02, 1.4337e-03),
    10: (2.6229, -1.9937e-01, 1.7515e-01, -8.0196e-02, 2.4967e-02, -5.0111e-03, 5.7093e-04, -2.7645e-05),
    11: (-11.789, -1.3447e-01, 8.1767e-02, -3.7878e-02, 1.1686e-02, -2.3069e-03, 2.5804e-04, -1.214e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482844B2/embodiment-7")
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

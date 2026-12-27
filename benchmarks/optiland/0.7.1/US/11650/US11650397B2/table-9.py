"""US11650397B2/table-9: camera lens, 7 elements, 14.186 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 14.186 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.449, 2.59, (1.773, 49.62)),  # 1
    (13.367, 9.679, None),
    (-21.099, 6.296, (1.835, 42.72)),
    (-27.339, 12.933, None),
    (70.821, 4.826, (1.835, 42.72)),  # 5
    (-70.821, 5.42, None),
    (INF, 5.435, None),  # 7: stop
    (19.439, 6.942, (1.497, 81.56)),
    (-30.51, 2.682, None),
    (-94.519, 2.5, (1.808, 22.76)),  # 10
    (21.323, 2.469, None),
    (25.687, 6.178, (1.593, 68.62)),
    (-62.987, 9.45, None),
    (-72.856, 6.0, (1.77, 49.35)),
    (-120.0, 0.5, None),  # 15
    (INF, 1.1, (1.517, 64.17)),
    (INF, 0.5, None),
    (INF, 1.1, (1.517, 64.17)),
    (INF, 3.389, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.772, 6.35e-06, 2.83e-08, 0.0, 0.0),
    9: (-3.47, 2.19e-05, -3.1e-08, 0.0, 0.0),
    15: (0.0, -5.36e-05, -3.43e-07, -1.03e-09, -2.78e-12),
    16: (0.0, -3.3e-05, -4.21e-07, 6.41e-10, 1.35e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11650397B2/table-9")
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
# From surface 15, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

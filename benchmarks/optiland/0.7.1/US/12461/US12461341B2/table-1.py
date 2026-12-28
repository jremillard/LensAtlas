"""US12461341B2/table-1: wide-angle lens, 8 elements, 6.233 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 6.233 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (-160.989, 0.703, (1.59, 67)),  # 1
    (4.433, 1.625, None),
    (29.705, 2.889, (1.95, 16.5)),
    (150.0, 0.695, None),
    (INF, 2.219, None),  # 5: stop
    (19.512, 2.61, (1.62, 64)),
    (-8.873, 0.057, None),
    (-7244.374, 2.332, (1.5, 82)),
    (-10.391, 0.057, None),
    (-13.854, 0.482, (1.76, 26)),  # 10
    (15.0, 1.186, None),
    (25.0, 3.041, (1.88, 37)),
    (-14.313, 0.057, None),
    (22.693, 3.669, (1.73, 55)),
    (-16.312, 0.057, None),  # 15
    (-42.649, 2.601, (1.8, 26)),
    (12.536, 5.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.494, -4.1e-04, 3.42e-07, 2.62e-07, -5.81e-09),
    7: (-0.00917, -1.5e-04, -3.38e-06, 3.16e-07, -3.99e-09),
    12: (-10.4, -5.83e-05, -1.41e-06, 1.08e-07, -1e-09),
    13: (-0.809, 1.05e-04, -2.05e-06, 7.22e-08, -2.48e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12461341B2/table-1")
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
out["bf"] = paraxial_focus(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))

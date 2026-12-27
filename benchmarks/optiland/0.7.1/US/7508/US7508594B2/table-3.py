"""US7508594B2/table-3: zoom lens, 17 elements, 12.3 to 34.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d10, d15, d21, d29; F/4 is assumed, no result depends on it
    1: (12.3, 4.0, 29.61, 2.96, 9.36, 37.874524),
    2: (20.0, 4.0, 13.12, 6.27, 6.88, 46.945124),
    3: (34.5, 4.0, 3.94, 11.77, 2.2, 61.828311),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.6843e-05, -2.0067e-08, 1.4141e-11, 7.546e-15),
    6: (0.0, 9.7713e-06, 6.716e-09, -2.5828e-10, 8.5535e-13),
    27: (0.0, -1.3257e-05, 1.6564e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d15, d21, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (83.806, 2.2, (1.7725, 49.6)),  # 1: stop
        (23.704, 4.8, None),
        (42.658, 1.7, (1.772, 49.6)),
        (21.41, 4.2, None),
        (55.556, 1.5, (1.804, 41.1)),  # 5
        (60.074, 7.7, None),
        (-78.903, 1.6, (1.804, 46.6)),
        (29.209, 1.61, None),
        (32.968, 3.55, (1.74935, 27.6)),
        (-536.613, d10, None),  # 10
        (36.07, 1.0, (1.80518, 25.4)),
        (17.456, 4.51, (1.55202, 51.1)),
        (-51.973, 0.1, None),
        (23.284, 3.5, (1.497, 81.6)),
        (-100.265, d15, None),  # 15
        (-67.918, 2.23, (1.84699, 23.8)),
        (-15.648, 1.2, (1.8061, 40.9)),
        (70.896, 1.09, None),
        (-38.916, 1.0, (1.804, 46.6)),
        (16.575, 2.86, (1.68419, 30.8)),  # 20
        (-136.202, d21, None),
        (47.505, 4.49, (1.497, 81.6)),
        (-18.378, 0.1, None),
        (-80.669, 5.03, (1.49788, 68.9)),
        (-13.545, 1.0, (1.79973, 28.9)),  # 25
        (-63.739, 0.1, None),
        (-523.909, 0.1, (1.52972, 42.7)),
        (-523.909, 2.34, (1.48749, 70.2)),
        (-41.321, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7508594B2/table-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
            is_stop=i == STOP,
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

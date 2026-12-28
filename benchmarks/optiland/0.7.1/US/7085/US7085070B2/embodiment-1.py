"""US7085070B2/embodiment-1: zoom lens, 8 elements, 3.249 to 9.744 mm, f/2.72 to 4.86. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d6, d9, d15, d20
    1: (3.2488, 2.7241, 0.898, 9.70505, 1.70893, 1),
    2: (5.63959, 3.4516, 3.28004, 4.27059, 4.75924, 1),
    3: (9.74406, 4.8572, 0.90004, 0.89565, 10.5163, 1),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8
    2: (0.0, -0.00063011, 6.3666e-06, -6.2546e-07),
    14: (0.0, 0.00029509, 5.8599e-05, 3.9534e-06),
    15: (0.0, 0.0041434, 0.00013121, 4.6939e-05),
    18: (0.0, 0.001825, 0.00010823, -2.0337e-05),
}  # fmt: skip


def rows(d6, d9, d15, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (61.5439, 0.7, (1.8061, 40.92)),  # 1
        (6.2081, 1.7, None),
        (INF, 6.8, None),
        (INF, 0.15, None),
        (12.7178, 1.55, (1.72916, 54.68)),  # 5
        (-72.0943, d6, None),
        (-9.2239, 0.7, (1.6968, 55.53)),
        (6.5, 1.35, (1.84666, 23.78)),
        (18.7314, d9, None),
        (INF, 0.0, None),  # 10: stop
        (4.79, 3.0, (1.7432, 49.34)),
        (-8, 0.7, (1.84666, 23.78)),
        (11.8703, 0.3, None),
        (8.3986, 1.0, (1.6935, 53.21)),
        (19.574, d15, None),  # 15
        (INF, 4.4, None),
        (-6.4029, 1.0, (1.58313, 59.38)),
        (-5.3597, 0.7, None),
        (INF, 0.6, (1.51633, 64.14)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7085070B2/embodiment-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

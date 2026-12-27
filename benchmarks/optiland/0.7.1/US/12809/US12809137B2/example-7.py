"""US12809137B2/example-7: zoom lens, 10 elements, 11.36 to 26.12 mm, f/5.11 to 6.63. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d15, d18, d20
    1: (11.36, 5.11, 23.17, 12.7, 1.25, 17.53),
    2: (16.06, 5.73, 12.46, 11.4, 3.15, 21.76),
    3: (26.12, 6.63, 0.67, 9.84, 14.19, 18.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -5.9755217e-06, 6.1678896e-08, -2.9075639e-09, 3.5816906e-11, -1.8225297e-13),
    6: (0.0, -4.4705476e-05, -2.2801537e-07, 7.8969626e-10, -8.9221503e-12, -5.3187853e-14),
    9: (0.0, 1.6138717e-05, -1.2522888e-07, 3.51492e-08, -4.4555075e-10, 0.0),
    10: (0.0, 6.2618362e-05, 7.4092425e-07, -2.0139856e-08, 1.2338528e-09, 0.0),
    19: (0.0, 6.9220809e-05, 7.9362784e-07, -3.7402804e-08, 6.1379722e-10, -3.9212122e-12),
    20: (0.0, 1.4805795e-04, 1.9672505e-07, -9.4639577e-09, 1.512274e-10, -8.6798362e-13),
}  # fmt: skip


def rows(d8, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (28.1549, 1.0074, (1.6516, 58.54)),  # 1
        (15.0603, 4.644, None),
        (24.5707, 0.6467, (1.64, 60.08)),
        (11.7364, 6.5085, None),
        (91.3532, 0.8749, (1.54436, 56.03)),  # 5
        (21.3895, 0.6649, None),
        (42.9233, 1.7135, (1.95906, 17.47)),
        (89.9532, d8, None),
        (9.5846, 1.7024, (1.66121, 20.35)),
        (18.0273, 0.1888, None),  # 10
        (29.5851, 0.7465, (2.00272, 19.32)),
        (10.7466, 0.3099, None),
        (18.7253, 1.7718, (1.72916, 54.68)),
        (-26.1858, 0.3979, None),
        (INF, d15, None),  # 15: stop
        (-225.8891, 3.26, (1.497, 81.54)),
        (-9.6927, 0.7499, (1.90525, 35.04)),
        (-12.178, d18, None),
        (-20.8224, 2.7458, (1.54436, 56.03)),
        (-62.0097, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-7")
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

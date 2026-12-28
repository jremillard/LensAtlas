"""US7599123B2/example-3: zoom lens, 12 elements, 18.54 to 53.4 mm, f/3.62 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d11, d15, d20
    1: (18.54, 3.62, 34.178, 2.47, 12.113, 37.721511),
    2: (35.11, 3.62, 12.471, 7.827, 6.756, 50.836357),
    3: (53.4, 5.78, 5.531, 12.067, 2.517, 65.212738),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.7921e-05, 2.5696e-08, -1.1686e-12, 1.8642e-13),
}  # fmt: skip


def rows(d6, d11, d15, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (80.437, 1.5, (1.5168, 64.12)),  # 1
        (17.205, 0.1, (1.55389, 38.09)),
        (15.012, 10.8, None),
        (-60.085, 1.0, (1.5168, 64.12)),
        (30.716, 3.0, (1.71736, 29.52)),  # 5
        (152.832, d6, None),
        (46.938, 2.5, (1.5168, 64.12)),
        (-50.104, 0.2, None),
        (23.342, 3.6, (1.5168, 64.12)),
        (-36.867, 1.5, (1.7552, 27.51)),  # 10
        (1555.847, d11, None),
        (INF, 1.8, None),  # 12: stop
        (-47.357, 2.0, (1.7495, 35.04)),
        (-11.884, 1.0, (1.71999, 50.24)),
        (37.372, d15, None),  # 15
        (-243.758, 2.7, (1.5168, 64.12)),
        (-23.094, 0.1, None),
        (65.009, 4.8, (1.5168, 64.12)),
        (-15.997, 1.0, (1.7495, 35.04)),
        (-52.132, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7599123B2/example-3")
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

"""US7599123B2/example-2: zoom lens, 12 elements, 18.54 to 53.4 mm, f/3.62 to 5.78. Optiland 0.7.1.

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
    1: (18.54, 3.62, 31.049, 4.28, 12.092, 39.182877),
    2: (35.09, 3.62, 9.706, 9.611, 6.761, 52.519182),
    3: (53.4, 5.78, 3.291, 14.668, 1.703, 65.080038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.6, -5.9986e-07, -1.179e-08, 5.8548e-11, -9.8309e-14),
}  # fmt: skip


def rows(d6, d11, d15, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (135.0, 1.5, (1.5168, 64.12)),  # 1
        (17.3, 0.1, (1.55389, 38.09)),
        (14.903, 12.0, None),
        (-50.108, 1.0, (1.5168, 64.12)),
        (68.845, 2.9, (1.71736, 29.52)),  # 5
        (-294.198, d6, None),
        (44.807, 1.5, (1.71736, 29.52)),
        (19.131, 3.7, (1.5168, 64.12)),
        (-56.682, 0.1, None),
        (21.025, 2.5, (1.5168, 64.12)),  # 10
        (218.524, d11, None),
        (INF, 1.8, None),  # 12: stop
        (-61.923, 2.0, (1.80518, 25.43)),
        (-14.412, 1.0, (1.804, 46.58)),
        (38.179, d15, None),  # 15
        (-350.143, 2.7, (1.5168, 64.12)),
        (-21.244, 0.1, None),
        (68.101, 4.8, (1.5168, 64.12)),
        (-16.293, 1.0, (1.7552, 27.51)),
        (-59.884, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7599123B2/example-2")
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

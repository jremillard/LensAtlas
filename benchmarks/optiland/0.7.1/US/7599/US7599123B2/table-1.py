"""US7599123B2/table-1: zoom lens, 12 elements, 18.54 to 53.4 mm, f/3.62 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d7, d12, d16, d21
    1: (18.54, 3.62, 29.917, 3.487, 12.74, 38.943929),
    2: (34.97, 3.62, 9.045, 9.501, 6.725, 51.586479),
    3: (53.4, 5.78, 2.222, 14.075, 2.151, 66.280478),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.4877e-05, 1.9704e-08, 4.9476e-12, 9.9439e-14),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (120.114, 2.0, (1.5168, 64.12)),  # 1
        (16.936, 0.1, (1.55389, 38.09)),
        (15.331, 10.8, None),
        (-83.532, 1.0, (1.51823, 58.89)),
        (32.979, 1.2, None),  # 5
        (31.8, 2.9, (1.71736, 29.52)),
        (97.637, d7, None),
        (41.033, 1.0, (1.75692, 31.59)),
        (18.279, 3.7, (1.5186, 69.89)),
        (-38.345, 0.1, None),  # 10
        (19.951, 2.5, (1.5168, 64.12)),
        (60.585, d12, None),
        (INF, 1.8, None),  # 13: stop
        (-37.083, 2.2, (1.78472, 25.68)),
        (-13.729, 1.0, (1.71999, 50.24)),  # 15
        (48.172, d16, None),
        (-131.46, 2.9, (1.5186, 69.89)),
        (-20.664, 0.5, None),
        (78.812, 4.9, (1.51823, 58.89)),
        (-15.343, 1.0, (1.7552, 27.51)),  # 20
        (-49.628, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7599123B2/table-1")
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

"""USRE39899E/example-1: zoom lens, 10 elements, 3.643 to 10.42 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d11, d17, d19; F/4 is assumed, no result depends on it
    1: (3.643, 4.0, 0.64, 4.43, 3.24, 1.61, 3.435592),
    2: (6.31, 4.0, 2.95, 2.13, 2.25, 2.3, 3.731477),
    3: (10.42, 4.0, 4.22, 0.86, 0.62, 3.55, 4.11009),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.218, -3.12469e-03, -2.0058e-04, 0.0, -3.98934e-06),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (123.446, 0.79, (1.84666, 23.78)),  # 1
        (26.028, 2.63, (1.48749, 70.23)),
        (-37.648, 0.12, None),
        (9.745, 2.16, (1.6968, 55.53)),
        (41.109, d5, None),  # 5
        (49.306, 0.56, (1.7725, 49.6)),
        (3.668, 1.97, None),
        (-6.439, 0.56, (1.48749, 70.21)),
        (7.824, 1.19, (1.84666, 23.78)),
        (-92.465, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (7.726, 1.29, (1.58913, 61.18)),
        (-15.28, 0.1, None),
        (5.743, 1.73, (1.72916, 54.68)),
        (-8.215, 0.2, None),  # 15
        (17.851, 0.46, (1.84666, 23.78)),
        (2.797, d17, None),
        (6.406, 1.07, (1.72916, 54.68)),
        (21.794, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("USRE39899E/example-1")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

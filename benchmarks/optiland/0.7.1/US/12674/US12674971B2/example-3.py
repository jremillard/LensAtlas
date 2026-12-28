"""US12674971B2/example-3: zoom lens, 6 elements, 0.48 to 0.47 mm, f/3.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, object distance, d4, d6, d15
    1: (0.48, 3.68, 10.0, 0.53, 1.15, 0.007409),
    2: (0.47, 3.68, 2.65, 0.73, 0.95, 0.008098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.672, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -3.30168e-01, 1.3694e-01, -7.41702e-01, -1.96539e+00),
    6: (0.0, -1.40109e-01, 3.80112e-02, -2.40209e-01, 0.0),
}  # fmt: skip


def rows(d4, d6, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.2, (1.883, 40.76)),  # 1
        (0.6, 0.4, None),
        (INF, 0.3, (1.494, 75.01)),
        (INF, d4, None),
        (-1.506, 0.45, (1.8061, 40.92)),  # 5
        (-1.511, d6, None),
        (INF, 0.0, None),  # 7: stop
        (3.179, 0.6, (1.816, 46.62)),
        (-4.176, 0.56, None),
        (1.729, 1.0, (1.57135, 52.95)),  # 10
        (-0.995, 0.3, (1.92286, 18.9)),
        (INF, 0.65, None),
        (1.146, 0.7, (1.51633, 64.14)),
        (INF, 0.35, (1.5051, 63.26)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US12674971B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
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
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))

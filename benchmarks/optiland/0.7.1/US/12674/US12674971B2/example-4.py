"""US12674971B2/example-4: lens with several focus positions, 6 elements, 0.48 mm, f/3.67. Optiland
0.7.1.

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
    1: (0.48, 3.67, 13.0, 0.45, 1.28, 0.002031),
    2: (0.48, 3.67, 2.7, 0.65, 1.08, 0.01144),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.372, 1.6463e+00, -2.92809e+00, 3.44475e+00, 0.0, 0.0),
    5: (0.0, -2.58176e-01, 3.60095e-01, -3.91154e+00, 1.57092e+01, -1.5797e+01),
    6: (0.0, -1.09866e-01, -4.34314e-01, 1.26895e+00, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d6, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.2, (1.883, 40.76)),  # 1
        (0.532, 0.42, None),
        (INF, 0.3, (1.494, 75.01)),
        (INF, d4, None),
        (-17.674, 0.45, (1.8061, 40.92)),  # 5
        (-6.158, d6, None),
        (INF, 0.0, None),  # 7: stop
        (3.635, 0.5, (1.834, 37.16)),
        (-3.277, 0.56, None),
        (1.378, 0.95, (1.43875, 94.66)),  # 10
        (-1.092, 0.3, (1.95906, 17.47)),
        (-6.368, 0.8, None),
        (1.319, 0.7, (1.51633, 64.14)),
        (INF, 0.35, (1.5051, 63.26)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US12674971B2/example-4")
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

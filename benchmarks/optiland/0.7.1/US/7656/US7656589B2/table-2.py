"""US7656589B2/table-2: zoom lens, 11 elements, 4.78 to 44.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d23; F/4 is assumed, no result depends on it
    1: (4.78, 4.0, 0.6, 15.243, 4.753, 2.9, 0.918644),
    2: (14.72, 4.0, 10.17, 5.67, 7.992, 5.976, 0.931882),
    3: (44.91, 4.0, 20.532, 1.27, 12.659, 2.315, 0.953545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.28e-04, -2.22e-06, -4.62e-08, 1.16e-09),
    7: (0.0, -2.44e-04, -1.16e-05, 1.43e-06, -1.42e-07),
    15: (0.0, -1.69e-03, -4.94e-05, -1.27e-05, 7.18e-07),
    20: (0.0, -3.63e-04, 3.94e-05, -2.4e-06, 6.86e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (44.582, 0.8, (1.84666, 23.8)),  # 1
        (26.691, 3.3, (1.497, 81.6)),
        (-177.214, 0.15, None),
        (21.361, 2.3, (1.72916, 54.7)),
        (48.646, d5, None),  # 5
        (119.993, 1.0, (1.8047, 41)),
        (4.711, 3.12, None),
        (-11.479, 0.6, (1.6968, 55.5)),
        (49.045, 0.2, None),
        (16.407, 1.43, (1.92286, 20.9)),  # 10
        (-47.289, d11, None),  # 11: stop
        (INF, 0.3, None),
        (4.589, 1.889, (1.48749, 70.4)),
        (-114.811, 1.375, None),
        (10.54, 1.535, (1.80359, 40.8)),  # 15
        (-26.909, 0.6, (1.84666, 23.8)),
        (6.154, d17, None),
        (11.669, 1.25, (1.6516, 58.4)),
        (34.478, d19, None),
        (133.01, 0.95, (1.51443, 63.3)),  # 20
        (-28.868, 0.6, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7656589B2/table-2")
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

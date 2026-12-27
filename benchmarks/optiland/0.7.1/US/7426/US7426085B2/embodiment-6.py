"""US7426085B2/embodiment-6: zoom lens, 13 elements, 5.6 to 55.94 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d14, d20, d22, d27; F/4 is assumed, no result depends on it
    1: (5.6, 4.0, 0.6, 21.053, 6.441, 10.605, 1.086034),
    2: (17.78, 4.0, 10.692, 8.984, 8.524, 20.591, 1.076789),
    3: (55.94, 4.0, 19.499, 2.1, 13.872, 22.126, 1.100681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.05463e-04, 1.42715e-06, -7.30631e-08, 5.54472e-09),
    16: (0.0, -6.02689e-05, 2.80713e-08, -9.04056e-09, 0.0),
    21: (0.0, -1.1331e-04, -4.35396e-07, 3.74061e-08, -1.3227e-09),
}  # fmt: skip


def rows(d5, d14, d20, d22, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (37.063, 1.0, (1.84666, 23.78)),  # 1
        (24.652, 4.6, (1.497, 81.61)),
        (INF, 0.15, None),
        (26.244, 2.9, (1.7725, 49.65)),
        (77.733, d5, None),  # 5
        (77.733, 0.65, (1.834, 37.35)),
        (6.477, 2.861, None),
        (INF, 9.0, (1.62299, 58.11)),
        (INF, 0.65, None),
        (-25.209, 1.1, (1.60602, 57.44)),  # 10
        (25.41, 0.6, None),
        (65.498, 2.0, (1.84666, 23.78)),
        (-15.314, 0.6, (1.72916, 54.66)),
        (-117.149, d14, None),  # 14: stop
        (INF, 1.8, None),  # 15
        (11.411, 2.0, (1.74993, 45.37)),
        (5567.666, 3.17, None),
        (8.561, 1.8, (1.6516, 58.44)),
        (51.156, 0.6, (1.84666, 23.78)),
        (6.246, d20, None),  # 20
        (9.563, 2.0, (1.5145, 63.05)),
        (20.711, d22, None),
        (13.588, 2.15, (1.6968, 55.48)),
        (-13.588, 0.6, (1.84666, 23.78)),
        (-40.372, 0.5, None),  # 25
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7426085B2/embodiment-6")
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

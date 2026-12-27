"""US8411370B2/embodiment-6: zoom lens, 13 elements, 4.78 to 85.6 mm, f/3.3 to 5.74. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d20, d23
    1: (4.78, 3.3, 0.35, 18.23, 7.2, 4.208, 4.184),
    2: (16.01, 4.17, 13.533, 7.03, 3.085, 11.315, 7.75),
    3: (85.6, 5.74, 26.958, 0.45, 0.7, 23.895, 4.997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.94783e-04, -9.6013e-08, -1.47436e-07, 1.56181e-09),
    7: (0.0, -2.68801e-04, 1.71359e-05, 1.13507e-07, -7.16649e-09),
    10: (-2.57276, -4.2716e-04, 2.41367e-05, -6.2857e-07, 0.0),
    11: (0.0, -7.03057e-04, 2.24884e-05, -1.06302e-06, 1.13224e-08),
    15: (0.0, -5.94875e-04, -9.46913e-06, -7.72064e-07, 0.0),
    21: (0.0, -3.19776e-05, 1.58179e-06, -3.70953e-08, 4.94926e-10),
}  # fmt: skip


def rows(d5, d11, d17, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (55.361, 0.9, (1.84666, 23.78)),  # 1
        (31.874, 4.62, (1.497, 81.608)),
        (-153.898, 0.15, None),
        (26.765, 2.785, (1.72916, 54.674)),
        (63.037, d5, None),  # 5
        (128.554, 0.3, (1.80139, 45.45)),
        (6.49, 2.916, None),
        (-17.5, 0.45, (1.755, 52.323)),
        (9.096, 0.25, None),
        (7.0, 1.841, (1.92286, 20.88)),  # 10
        (21.077, d11, None),
        (INF, 0.0, None),  # 12: stop
        (6.398, 1.461, (1.497, 81.608)),
        (-62.405, 1.65, None),
        (12.951, 1.2, (1.76802, 49.241)),  # 15
        (-42.137, 0.4, (1.8061, 33.269)),
        (8.0, d17, None),
        (24.656, 1.35, (1.618, 63.39)),
        (-16.655, 0.35, (1.68893, 31.161)),
        (-41.958, d20, None),  # 20
        (14.66, 1.627, (1.7433, 49.326)),
        (-160.0, 0.4, (1.84666, 23.78)),
        (42.012, d23, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8411370B2/embodiment-6")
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

"""US8253845B2/example-6: zoom lens, 9 elements, 5.17 to 24.37 mm, f/3.93 to 6.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d19
    1: (5.17, 3.93, 0.3, 9.375, 3.772, 2.981, 0.006818),
    2: (11.23, 4.66, 5.341, 2.968, 3.372, 5.911, 0.016926),
    3: (24.37, 6.06, 10.917, 0.73, 10.595, 3.369, 0.031877),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    14: (-4.61387787, 8.13204378e-04, -5.53037663e-03, -4.64110812e-03, 8.727209e-04, -2.58331158e-04, -3.06479538e-04, 9.77868234e-05, -7.21253379e-06),
    15: (-0.90248406, 2.02614939e-03, -4.44681983e-03, 7.28542019e-04, -3.8814689e-03, 1.72529579e-03, 4.16028769e-04, -5.95600076e-04, 1.59494294e-04),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (22.506, 0.63, (1.94595, 17.98)),  # 1
        (14.9504, 2.31, (1.83481, 42.71)),
        (-938.1489, d3, None),
        (986.9091, 0.54, (1.883, 40.76)),
        (4.8417, 1.65, None),  # 5
        (113.4935, 0.51, (1.883, 40.76)),
        (9.7605, 0.13, None),
        (6.8766, 1.95, (1.92286, 20.88)),
        (30.108, d9, None),
        (INF, 0.8, None),  # 10: stop
        (3.5538, 3.02, (1.62041, 60.29)),
        (-9.531, 0.6, (1.92, 21.55)),
        (39.7011, 0.2, None),
        (5.3459, 0.89, (1.56865, 58.62)),
        (3.3722, d15, None),  # 15
        (8.9999, 1.8, (1.60934, 47.74)),
        (40.0, d17, None),
        (INF, 0.85, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8253845B2/example-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

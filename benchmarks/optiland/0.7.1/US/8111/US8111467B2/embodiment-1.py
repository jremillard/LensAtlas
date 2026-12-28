"""US8111467B2/embodiment-1: zoom lens, 8 elements, 4.65 to 13.52 mm, f/3.47 to 4.66. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d11, d14, d18
    1: (4.65, 3.47, 0.35, 3.871, 5.086, 6.483),
    2: (7.81, 3.97, 2.236, 1.985, 3.033, 8.536),
    3: (13.52, 4.66, 3.87, 0.35, 1.021, 10.548),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, -0.000318865, 2.18653e-05, -1.79184e-06, 1.20754e-07),
    6: (0.0, 2.81187e-05, 3.29931e-05, -2.77126e-06, 1.61242e-07),
    12: (0.0, -0.000477065, -0.000229241, 6.68947e-05, -8.32781e-06),
    13: (0.0, 0.000495287, -0.000240141, 6.73197e-05, -8.10232e-06),
    15: (0.0, -0.00127021, -0.000248685, 5.54311e-05, -8.25283e-06),
    16: (0.0, 0.00141726, -0.000222841, 4.9901e-05, -7.9276e-06),
}  # fmt: skip


def rows(d6, d11, d14, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (47.991, 0.52, (1.92286, 20.88)),  # 1
        (8.288, 1.155, None),
        (INF, 5.9, (1.7589, 43.93)),
        (INF, 0.2, None),
        (8.528, 1.594, (1.77377, 47.17)),  # 5
        (-15.074, d6, None),
        (25.8, 0.38, (1.83481, 42.72)),
        (4.616, 0.779, None),
        (-5.502, 0.33, (1.7725, 49.62)),
        (9.595, 0.754, (1.94595, 17.98)),  # 10
        (-65.051, d11, None),
        (6.541, 1.078, (1.4971, 81.56)),
        (-17.855, 0.674, None),
        (INF, d14, None),  # 14: stop
        (4.137, 1.525, (1.4971, 81.56)),  # 15
        (-12.618, 0.48, None),
        (5.146, 0.4, (1.94595, 17.98)),
        (3.166, d18, None),
        (INF, 0.8, (1.5168, 64.2)),
        (INF, 0.9, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8111467B2/embodiment-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

"""US8351129B2/example-1: zoom lens, 12 elements, 5.04 to 34.95 mm, f/4.12 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d16, d21, d23
    1: (5.04, 4.12, 0.32, 7.69, 6.4, 3.79, 3.2),
    2: (13.18, 5.18, 4.47, 3.54, 2.88, 8.42, 2.1),
    3: (34.95, 6.4, 7.71, 0.3, 0.5, 8.96, 3.95),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (0.487, 0.000124587, 0.0, 0.0, 0.0),
    10: (0.0, -0.000851761, -1.93183e-05, 0.0, 0.0),
    15: (-1.001, 2.68004e-05, 0.0, 0.0, 0.0),
    17: (-0.3, -0.000265386, -1.1016e-05, -9.76481e-07, 0.0),
    21: (0.0, 0.00295596, 0.00014276, 1.01377e-05, -3.45914e-07),
    25: (0.0, 0.000947414, -1.34041e-05, 3.2987e-07, -1.0336e-09),
}


def rows(d8, d13, d16, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (104.846, 0.6, (1.82115, 24.06)),  # 1
        (12.929, 1.9, None),
        (INF, 8.4, (1.883, 40.76)),
        (INF, 0.1, None),
        (166.189, 1.48, (1.497, 81.61)),  # 5
        (-14.594, 0.1, None),
        (13.802, 1.63, (1.64, 60.08)),
        (-32.35, d8, None),
        (-24.439, 0.5, (1.8061, 40.92)),
        (4.9, 1.2, None),  # 10
        (-13.172, 0.5, (1.7725, 49.6)),
        (8.464, 1.07, (1.92286, 18.9)),
        (-180.485, d13, None),
        (INF, 0.5, None),  # 14: stop
        (6.794, 0.94, (1.6935, 53.21)),  # 15
        (15.121, d16, None),
        (4.658, 1.82, (1.497, 81.61)),
        (-16.502, 1.06, None),
        (12.737, 1.13, (1.5927, 35.31)),
        (-12.769, 0.5, (1.82115, 24.06)),  # 20
        (5.889, d21, None),
        (-13.689, 0.5, (1.883, 40.8)),
        (38.683, d23, None),
        (12.178, 2.75, (1.52542, 55.78)),
        (-7.338, 0.3, None),  # 25
        (INF, 1.55, (1.51633, 64.14)),
        (INF, 0.34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8351129B2/example-1")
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

"""US8922907B2/example-2: zoom lens, 12 elements, 16.48 to 130.95 mm, f/3.6 to 5.81. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d13, d18, d24
    1: (16.48, 3.6, 1.578, 18.799, 23.243, 37.997681),
    2: (33.0, 4.366, 14.17, 10.039, 9.584, 53.518939),
    3: (130.95, 5.813, 39.258, 0.8, 1.1, 85.556988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.0, 1.60211e-05, -1.53658e-08, 5.63158e-12, 4.04797e-13),
    21: (-0.0049, -1.2831e-05, 3.59226e-09, -9.0218e-11, 3.64952e-13),
}  # fmt: skip


def rows(d5, d13, d18, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (162.3269, 1.3, (1.92286, 20.8)),  # 1
        (71.1226, 4.64, (1.618, 63.33)),
        (-374.1152, 0.1, None),
        (45.1739, 2.57, (1.816, 46.62)),
        (97.8402, d5, None),  # 5
        (97.8402, 1.15, (1.816, 46.62)),
        (12.2294, 5.33, None),
        (-33.9525, 0.75, (1.883, 40.77)),
        (36.9369, 0.1, None),
        (25.7232, 3.47, (1.8081, 22.76)),  # 10
        (-28.3901, 1.59, None),
        (-16.5711, 0.75, (1.883, 40.77)),
        (-35.4645, d13, None),
        (INF, 1.6, None),  # 14: stop
        (32.9344, 0.8, (1.91082, 35.25)),  # 15
        (23.1087, 0.32, None),
        (25.7959, 2.92, (1.5186, 69.98)),
        (-62.2226, d18, None),
        (23.1617, 7.95, (1.55332, 71.69)),
        (199.7331, 4.59, None),  # 20
        (80.5756, 3.0, (1.91082, 35.25)),
        (20.932, 0.45, None),
        (22.9375, 10.0, (1.497, 81.54)),
        (-33.2396, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8922907B2/example-2")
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

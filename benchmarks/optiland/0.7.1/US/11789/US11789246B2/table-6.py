"""US11789246B2/table-6: zoom lens, 11 elements, 9.38 to 24.48 mm, f/1.86 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d15, d17, d22
    1: (9.38, 1.86, 33.328, 6.395, 2.448, 7.233, 2.496025),
    2: (15.16, 2.34, 17.273, 1.496, 6.207, 10.691, 2.496241),
    3: (24.48, 2.9, 3.918, 1.496, 12.351, 15.061, 2.497232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.488, 1.078e-04, -3.224e-07, 1.13e-09, -1.639e-12),
    4: (0.0, 1.127e-05, 9.434e-09, -3.189e-11, 1.816e-13),
    8: (-1.946, 2.454e-05, 1.313e-08, 0.0, 0.0),
    9: (0.0, 1.85e-05, -1.161e-08, 0.0, 0.0),
    15: (0.0, 1.532e-05, 1.146e-07, -3.308e-10, 1.869e-12),
    17: (0.0, 1.514e-05, -3.425e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d7, d15, d17, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (90.635, 1.904, (1.6935, 53.2)),  # 1
        (12.692, 12.707, None),
        (-43.961, 1.36, (1.5891, 61.2)),
        (94.705, 0.204, None),
        (36.364, 3.4, (2.0007, 25.5)),  # 5
        (137.48, d6, None),
        (INF, d7, None),  # 7: stop
        (19.25, 4.42, (1.7433, 49.3)),
        (-87.249, 2.324, None),
        (42.229, 2.924, (1.5932, 67.9)),  # 10
        (-42.229, 0.952, (1.738, 32.3)),
        (16.308, 3.907, None),
        (28.541, 0.952, (1.7283, 28.4)),
        (19.153, 4.624, (1.4971, 81.5)),
        (-24.109, d15, None),  # 15
        (378.265, 1.088, (1.7433, 49.3)),
        (32.168, d17, None),
        (39.13, 4.216, (1.8348, 42.7)),
        (-74.718, 1.224, (1.6889, 31.2)),
        (-262.292, 5.937, None),  # 20
        (INF, 2.123, (1.5168, 63.9)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11789246B2/table-6")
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

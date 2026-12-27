"""US11789246B2/table-16: zoom lens, 11 elements, 9.52 to 24.84 mm, f/1.86 to 2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d15, d17, d19, d23
    1: (9.52, 1.86, 33.62, 6.919, 3.249, 6.304, 6.527, 2.202949),
    2: (15.38, 2.37, 18.45, 0.973, 7.179, 9.826, 6.537, 2.203132),
    3: (24.84, 2.93, 4.711, 1.391, 13.024, 14.981, 6.87, 2.20078),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.051, 7.417e-05, -1.332e-07, 4.21e-10, -6.374e-13),
    4: (0.0, 9.044e-06, 4.587e-09, 2.992e-11, 1.515e-14),
    8: (-0.313, -4.417e-07, 1.966e-08, 0.0, 0.0),
    9: (0.0, 1.278e-05, 8.994e-09, 0.0, 0.0),
    15: (0.0, 1.187e-05, 5.679e-08, -9.484e-10, 5.882e-12),
    16: (0.0, 3.405e-05, 3.755e-08, 0.0, 0.0),
    17: (0.0, 5.05e-05, 3.429e-08, 3.867e-10, -2.196e-12),
    18: (0.0, -5.487e-06, 1.209e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d7, d15, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (91.25, 1.932, (1.6935, 53.2)),  # 1
        (13.23, 12.658, None),
        (-50.417, 1.38, (1.5891, 61.1)),
        (71.694, 0.483, None),
        (36.339, 3.45, (2.0007, 25.5)),  # 5
        (118.316, d6, None),
        (INF, d7, None),  # 7: stop
        (19.982, 4.278, (1.7433, 49.3)),
        (304.357, 2.484, None),
        (24.138, 3.312, (1.5932, 67.9)),  # 10
        (301.893, 0.69, (1.738, 32.3)),
        (14.52, 3.45, None),
        (21.813, 1.242, (1.7283, 28.4)),
        (15.913, 4.83, (1.4971, 81.5)),
        (-28.043, d15, None),  # 15
        (-439.009, 1.104, (1.7433, 49.3)),
        (41.31, d17, None),
        (39.581, 4.416, (1.6226, 58.2)),
        (-68.087, d19, None),
        (-175.4305, 1.811, (1.7725, 49.6)),  # 20
        (-498.7061, 0.84622, None),
        (INF, 1.55, (1.5168, 63.8)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11789246B2/table-16")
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

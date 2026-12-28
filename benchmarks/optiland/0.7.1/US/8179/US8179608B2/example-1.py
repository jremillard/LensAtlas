"""US8179608B2/example-1: zoom lens, 13 elements, 6.69 to 63.04 mm, f/3.1 to 5.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d11, d15, d24, d27
    1: (6.69, 3.1, 0.74, 9.84, 14.28, 9.74, 4.6),
    2: (17.67, 3.88, 7.15, 4.32, 4.87, 13.6, 10.16),
    3: (63.04, 5.64, 15.28, 0.81, 0.5, 24.11, 4.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.0196634, 6.95999e-06, -7.39743e-08, 1.55845e-08, 4.9266e-10),
    16: (-0.41265, -5.17406e-05, -7.18644e-07, -6.23045e-10, 0.0),
    21: (-0.405809, -5.39304e-05, 1.49263e-06, -4.1495e-08, 1.7716e-09),
    25: (0.73269, 5.83938e-06, -8.36645e-07, 3.72222e-08, -5.21415e-10),
}  # fmt: skip


def rows(d5, d11, d15, d24, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (43.277, 1.25, (1.84666, 23.8)),  # 1
        (22.5, 3.68, (1.59201, 67)),
        (331.179, 0.08, None),
        (22.316, 3.01, (1.7725, 49.6)),
        (87.317, d5, None),  # 5
        (237.841, 1.0, (1.84862, 40)),
        (7.366, 3.22, None),
        (-16.992, 0.75, (1.7725, 49.6)),
        (26.851, 0.05, None),
        (16.206, 1.59, (1.94595, 18)),  # 10
        (-893.871, d11, None),
        (INF, 8.75, (1.834, 37.2)),
        (INF, 1.2, None),
        (-35.429, 0.5, (1.48749, 70.2)),
        (-61.631, d15, None),  # 15
        (7.87, 3.04, (1.58913, 61.1)),
        (-32.01, 0.16, None),
        (-161.853, 0.55, (1.8061, 33.3)),
        (13.438, 1.72, None),
        (INF, 4.11, None),  # 20: stop
        (11.385, 2.95, (1.497002, 81.6)),
        (-41.23, 2.73, None),
        (-7.583, 0.55, (1.7432, 49.3)),
        (-12.362, d24, None),
        (22.329, 2.49, (1.6935, 53.2)),  # 25
        (-45.027, 0.55, (1.84666, 23.9)),
        (-10000.0, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8179608B2/example-1")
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

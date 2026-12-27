"""US8179608B2/example-2: zoom lens, 13 elements, 6.53 to 62.43 mm, f/3.48 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d11, d15, d23, d25, d28
    1: (6.53, 3.48, 0.95, 11.01, 14.82, 2.75, 8.27, 8.89),
    2: (22.2, 4.86, 8.35, 3.6, 3.97, 13.6, 4.69, 12.41),
    3: (62.43, 5.74, 15.47, 1.0, 0.35, 17.23, 9.43, 7.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-10205.5, -1.30281e-05, 1.29366e-07, 0.0),
    7: (-0.191728, -4.85642e-05, -8.28741e-07, 0.0),
    16: (-1.40343, 7.67948e-05, 1.3465e-07, -7.9813e-10),
    17: (3.81603, 8.57577e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (30.882, 1.2, (1.84666, 23.9)),  # 1
        (20.372, 3.9, (1.497, 81.5)),
        (189.124, 0.1, None),
        (22.341, 2.2, (1.6968, 55.5)),
        (96.515, d5, None),  # 5
        (645.267, 1.05, (1.84954, 40.1)),
        (7.173, 3.85, None),
        (-13.133, 0.6, (1.804, 46.6)),
        (413.861, 0.1, None),
        (29.085, 1.8, (1.94595, 18)),  # 10
        (-41.398, d11, None),
        (INF, 8.5, (1.834, 37.2)),
        (INF, 1.0, None),
        (-11.521, 0.6, (1.48749, 70.2)),
        (-14.85, d15, None),  # 15
        (9.215, 2.5, (1.58313, 59.4)),
        (-29.635, 1.0, None),
        (INF, 1.0, None),  # 18: stop
        (16.958, 0.6, (1.84666, 23.9)),
        (7.903, 0.9, None),  # 20
        (20.964, 1.5, (1.48749, 70.2)),
        (-100.005, 0.35, None),
        (INF, d23, None),
        (-44.306, 0.7, (1.48749, 70.2)),
        (63.018, d25, None),  # 25
        (16.128, 2.4, (1.48749, 70.2)),
        (-26.827, 0.6, (1.7725, 49.6)),
        (-46.784, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8179608B2/example-2")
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

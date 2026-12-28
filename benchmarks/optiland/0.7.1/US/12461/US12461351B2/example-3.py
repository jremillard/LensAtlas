"""US12461351B2/example-3: zoom lens, 22 elements, 45.23 to 130.93 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d14, d21, d23, d26
    1: (45.23, 2.28, 27.16, 3.68, 37.27, 3.02, 19.9),
    2: (72.47, 2.28, 17.75, 29.19, 9.96, 10.88, 13.85),
    3: (130.93, 2.28, 10.05, 54.7, 4.81, 2.61, 1.75),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, 1.2174e-06, -3.38308e-11, -6.88824e-14),
}  # fmt: skip


def rows(d14, d21, d23, d26):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (4420.0, 6.34, (1.58913, 61.1)),  # 1
        (-249.93, 0.2, None),
        (-1268.823, 2.9, (1.6968, 55.5)),
        (151.21, 26.96, None),
        (-122.492, 2.35, (1.64, 60.1)),  # 5
        (116.019, 4.5, (1.84669, 23.9)),
        (270.082, 4.05, None),
        (437.925, 8.9, (1.497, 81.5)),
        (-113.504, 0.3, None),
        (184.954, 2.3, (1.84669, 23.9)),  # 10
        (81.804, 12.44, (1.497, 81.5)),
        (-199.182, 0.2, None),
        (76.238, 9.46, (1.713, 53.9)),
        (365.206, d14, None),
        (1260.324, 1.3, (1.53775, 74.7)),  # 15
        (43.043, 4.54, None),
        (-694.022, 1.2, (1.65412, 39.7)),
        (39.942, 4.33, (1.80808, 22.7)),
        (120.907, 5.0, None),
        (-51.452, 1.3, (1.56883, 56.4)),  # 20
        (-342.666, d21, None),
        (-73.916, 1.4, (1.43875, 94.7)),
        (2437.0, d23, None),
        (INF, 1.41, None),  # 24: stop
        (85.661, 6.28, (1.8919, 37.1)),  # 25
        (-191.502, d26, None),
        (45.603, 6.39, (1.713, 53.9)),
        (278.988, 1.88, None),
        (104.458, 2.0, (1.85478, 24.8)),
        (28.971, 11.39, (1.43875, 94.7)),  # 30
        (-113.841, 3.61, None),
        (381.703, 7.57, (1.62041, 60.3)),
        (-33.958, 1.3, (1.8, 29.8)),
        (-178.262, 0.49, None),
        (114.848, 7.94, (1.89286, 20.4)),  # 35
        (-30.923, 1.2, (1.85025, 30.1)),
        (38.569, 10.34, None),
        (76.23, 3.33, (1.83481, 42.7)),
        (1349.526, 53.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461351B2/example-3")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

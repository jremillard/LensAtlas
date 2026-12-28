"""US7136231B2/example-8: zoom lens, 18 elements, 28.8 to 290.99 mm, f/3.99 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d14, d26, d31
    1: (28.8, 3.99, 1.5536, 27.3832, 6.0825, 39.56871),
    2: (100.0, 5.31, 35.968, 12.267, 2.2082, 75.27933),
    3: (290.99, 5.9, 60.9566, 1.0, 1.5269, 91.825438),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-6.3669, 6.2843e-06, 7.317e-09, -6.0486e-11, 1.9131e-13),
    18: (0.0, -2.8655e-06, 7.408e-09, 3.4886e-11, -1.9586e-14),
    28: (0.0, 1.1991e-05, -8.1306e-09, 1.085e-10, -7.3969e-13),
}  # fmt: skip


def rows(d5, d14, d26, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (93.2544, 1.9, (1.84666, 23.78)),  # 1
        (67.4338, 7.6, (1.497, 81.61)),
        (-870.3714, 0.1, None),
        (63.9756, 4.95, (1.497, 81.61)),
        (169.1582, d5, None),  # 5
        (170.7827, 0.2, (1.51742, 52.42)),
        (116.1866, 1.15, (1.72916, 54.66)),
        (17.5797, 6.35, None),
        (-44.134, 1.0, (1.7725, 49.61)),
        (69.9097, 0.1, None),  # 10
        (37.252, 4.3, (1.84666, 23.78)),
        (-47.1656, 1.85, None),
        (-25.1574, 0.9, (1.83481, 42.72)),
        (-206.1842, d14, None),
        (22.9038, 5.25, (1.62041, 60.29)),  # 15
        (-75.3318, 0.8, (1.8061, 40.94)),
        (1045.3379, 0.1, None),
        (100.0, 1.45, (1.58913, 61.18)),
        (167.7113, 1.0, None),
        (INF, 4.75, None),  # 20: stop
        (33.2835, 4.75, (1.603, 65.47)),
        (-32.1197, 0.8, (1.80518, 25.43)),
        (-82.2892, 3.2, None),
        (-23.5322, 0.8, (1.834, 37.17)),
        (323.3398, 1.8, (1.58913, 61.18)),  # 25
        (-277.1591, d26, None),
        (106.3107, 5.5, (1.58913, 61.18)),
        (-31.4892, 0.1, None),
        (126.8073, 8.1, (1.6668, 33.04)),
        (-15.4408, 0.9, (1.83481, 42.72)),  # 30
        (233.8464, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7136231B2/example-8")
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

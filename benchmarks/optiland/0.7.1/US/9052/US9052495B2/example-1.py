"""US9052495B2/example-1: zoom lens, 15 elements, 10.3 to 14.2 mm, f/3.5 to 3.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d8, d14, d18, d29
    1: (10.3, 3.5, 20.36, 1.0, 6.23, 35.0),
    2: (15.27, 3.99, 8.83, 4.57, 3.87, 41.57),
    3: (21.34, 4.6, 2.0, 6.45, 1.64, 51.36),
    4: (12.67, 3.73, 13.79, 3.0, 5.03, 37.88),
    5: (14.2, 3.88, 10.65, 3.99, 4.33, 40.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.92019e-05, -5.87235e-08, 8.77111e-11, -6.94517e-14, 2.55497e-17),
    3: (0.0, 1.49178e-04, -2.10295e-07, -1.15204e-10, 6.01634e-13, -4.65199e-16),
    4: (0.0, 1.65356e-04, 1.63395e-07, -1.52309e-09, -3.16468e-12, 2.22892e-14),
    22: (0.0, 1.35298e-05, -6.6106e-09, -3.12384e-09, -6.54127e-11, 7.25207e-13),
    23: (0.0, 3.64403e-05, 2.26761e-07, -2.61424e-09, -5.36396e-11, 3.99885e-13),
    29: (0.0, 4.66521e-05, -9.6997e-08, 5.51644e-09, -5.89444e-11, 2.23821e-13),
}  # fmt: skip


def rows(d8, d14, d18, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (-319.141, 3.5, (1.58313, 59.4)),  # 1
        (18.857, 1.93, None),
        (140.907, 2.38, (1.6404, 18.9)),
        (63.695, 11.43, None),
        (-69.557, 1.5, (1.7725, 49.6)),  # 5
        (20.374, 0.81, None),
        (21.384, 4.3, (1.84666, 23.8)),
        (91.356, d8, None),
        (508.092, 1.3, (1.90366, 31.3)),
        (11.43, 4.15, (1.65412, 39.7)),  # 10
        (-56.784, 2.21, None),
        (INF, 1.29, None),  # 12: stop
        (27.028, 2.94, (1.51742, 52.4)),
        (-23.13, d14, None),
        (-27.846, 0.8, (1.7725, 49.6)),  # 15
        (31.888, 0.15, None),
        (23.752, 2.2, (1.84666, 23.8)),
        (119.997, d18, None),
        (25.216, 3.66, (1.48749, 70.2)),
        (-25.23, 1.0, (1.90366, 31.3)),  # 20
        (31.73, 0.79, None),
        (48.864, 2.39, (1.6404, 18.9)),
        (-29.849, 0.1, None),
        (82.307, 4.63, (1.48749, 70.2)),
        (-15.84, 0.15, None),  # 25
        (-43.656, 1.0, (1.6355, 23.9)),
        (19.695, 0.21, None),
        (17.359, 5.71, (1.48749, 70.2)),
        (-649.985, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9052495B2/example-1")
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

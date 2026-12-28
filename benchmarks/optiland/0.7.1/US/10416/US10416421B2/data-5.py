"""US10416421B2/data-5: zoom lens, 19 elements, 18.51 to 193.99 mm, f/3.52 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d27, d34
    1: (18.51, 3.52, 36.43, 0.9, 23.85, 3.24, 2.05, 11.33),
    2: (59.97, 5.14, 12.83, 27.72, 7.38, 5.21, 5.09, 25.27),
    3: (193.99, 6.45, 4.03, 53.4, 1.0, 10.29, 1.2, 41.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.78644e-06, 1.05152e-08, -1.1443e-10, 7.85577e-13),
    14: (-1.6765, 2.40641e-05, -1.75453e-08, 2.04022e-09, -1.08825e-11),
    15: (0.0, 6.89463e-06, 3.40018e-08, 1.89575e-09, -1.36559e-11),
    19: (0.0, -2.54904e-05, 5.0383e-08, -5.69915e-10, -1.60179e-12),
    29: (0.0, -2.04091e-05, -7.25882e-08, -2.97304e-09, 1.76166e-11),
}  # fmt: skip


def rows(d5, d13, d24, d27, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (88.536, 1.5, (1.95375, 32.3)),  # 1
        (57.884, 7.39, (1.497, 81.5)),
        (-785.126, 0.15, None),
        (53.245, 5.85, (1.497, 81.5)),
        (254.799, d5, None),  # 5
        (103.381, 1.4, (1.8322, 40.1)),
        (13.852, 5.94, None),
        (-25.557, 1.0, (1.83481, 42.7)),
        (59.687, 0.15, None),
        (33.564, 4.76, (1.80809, 22.8)),  # 10
        (-30.301, 1.59, None),
        (-16.774, 0.9, (1.83481, 42.7)),
        (-28.847, d13, None),
        (17.522, 3.0, (1.58313, 59.4)),
        (-261.456, 1.0, None),  # 15
        (INF, 3.74, None),  # 16: stop
        (70.206, 1.95, (1.6516, 58.5)),
        (22.002, 1.84, None),
        (23.403, 3.6, (1.58313, 59.4)),
        (-17.07, 0.86, (1.78472, 25.7)),  # 20
        (-28.261, 1.2, None),
        (-71.939, 0.8, (1.83481, 42.7)),
        (13.892, 4.15, (1.51742, 52.4)),
        (-50.567, d24, None),
        (20.349, 1.0, (1.78472, 25.7)),  # 25
        (14.736, 3.2, (1.6968, 55.5)),
        (334.26, d27, None),
        (19.815, 0.8, (1.72, 50.2)),
        (11.529, 7.66, None),
        (-38.97, 3.88, (1.6727, 32.1)),  # 30
        (-12.216, 0.8, (1.816, 46.6)),
        (-168.935, 0.15, None),
        (32.156, 4.03, (1.5927, 35.3)),
        (177.235, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10416421B2/data-5")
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

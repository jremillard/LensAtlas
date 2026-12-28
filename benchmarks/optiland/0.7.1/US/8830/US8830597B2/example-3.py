"""US8830597B2/example-3: zoom lens, 13 elements, 2.6 to 64.79 mm, f/1.85 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d22
    1: (2.6, 1.85, 36.33, 0.56, 24.74, 6.57, 0.97, 6.81),
    2: (20.51, 3.07, 6.26, 18.45, 6.85, 0.95, 5.25, 8.15),
    3: (64.79, 3.5, 1.99, 24.74, 0.57, 0.99, 5.07, 8.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-0.315922, -9.19978e-05, 3.609e-07, 6.56282e-09, 4.26809e-10, -7.62147e-11),
    16: (-9.79463, 1.37361e-04, 3.10899e-07, 3.75177e-09, -4.85642e-10, -6.89459e-11),
    21: (649081.0, -6.20723e-05, 2.40292e-05, -8.53404e-07, -1.57777e-07, 0.0),
    22: (-0.397997, 1.04662e-04, 1.91884e-05, -1.34853e-06, 5.06561e-07, -8.45556e-08),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (55.991, 1.2, (1.85478, 24.8)),  # 1
        (23.239, 4.0, (1.63854, 55.4)),
        (1347.216, 0.15, None),
        (28.018, 2.5, (1.804, 46.6)),
        (128.365, d5, None),  # 5
        (4563.454, 0.8, (1.883, 40.8)),
        (6.33, 1.9, None),
        (118.048, 0.6, (1.83481, 42.7)),
        (11.659, 1.2, None),
        (-18.905, 0.6, (1.804, 46.6)),  # 10
        (134.353, 0.3, None),
        (16.494, 2.0, (1.95906, 17.5)),
        (-316.248, d13, None),
        (INF, d14, None),  # 14: stop
        (9.901, 2.8, (1.55332, 71.7)),  # 15
        (-21.07, 2.6, None),
        (13.882, 0.6, (2.00069, 25.5)),
        (7.609, 0.5, None),
        (9.354, 2.5, (1.497, 81.5)),
        (-11.963, d20, None),  # 20
        (-2325.097, 0.6, (1.55332, 71.7)),
        (6.609, d22, None),
        (7.977, 2.73, (1.59522, 67.7)),
        (-10.769, 0.65, (1.84666, 23.8)),
        (-17.795, 0.5, None),  # 25
        (INF, 1.78, (1.544, 60)),
        (INF, 1.35, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8830597B2/example-3")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

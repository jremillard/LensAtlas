"""US11194137B2/data-3: zoom lens, 15 elements, 8.01 to 15.3 mm, f/3.78 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d18, d28
    1: (8.01, 3.78, 88.65, 20.47, 4.8, 12.0),
    2: (15.3, 4.6, None, 3.08, 4.07, 28.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 4.69356e-06, -1.22814e-07, 1.34084e-09, -5.51465e-12),
    12: (0.0, -3.21536e-05, 2.7172e-07, -3.2472e-09, 9.35193e-12),
    24: (0.0, -3.17129e-06, 3.78703e-08, -1.62056e-10, 5.04675e-13),
}  # fmt: skip


def rows(d10, d18, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (56.49, 2.0, (1.7725, 49.6)),  # 1
        (13.088, 13.22, None),
        (-87.448, 1.2, (1.76385, 48.5)),
        (56.343, 3.18, None),
        (-60.484, 1.2, (1.7725, 49.6)),  # 5
        (29.439, 0.15, None),
        (26.298, 6.32, (1.7876, 23.4)),
        (-33.786, 4.5, None),
        (-24.786, 1.0, (1.84666, 23.8)),
        (-50.968, d10, None),  # 10
        (INF, 1.58, None),
        (23.084, 4.8, (1.58313, 59.4)),
        (-11.573, 0.7, (1.801, 35)),
        (-20.802, 0.15, None),
        (83.388, 1.8, (1.8044, 39.6)),  # 15
        (-25.168, 0.7, (1.90366, 31.3)),
        (-236.86, 1.06, None),
        (INF, d18, None),  # 18: stop
        (31.814, 0.7, (1.83481, 42.7)),
        (17.928, 6.19, None),  # 20
        (-94.148, 0.7, (1.90366, 31.3)),
        (33.362, 4.0, (1.5927, 35.3)),
        (-53.356, 0.15, None),
        (28.697, 1.0, (1.854, 40.4)),
        (18.15, 6.92, (1.497, 81.5)),  # 25
        (-375.979, 0.15, None),
        (34.785, 4.58, (1.56732, 42.8)),
        (140.0, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11194137B2/data-3")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US11131829B2/example-1: zoom lens, 12 elements, 16 to 47.04 mm, f/3.5 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d23
    1: (16.0, 3.5, 37.77, 22.36, 1.45, 2.15, 10.94),
    2: (40.49, 5.3, 18.64, 2.57, 2.47, 6.17, 22.37),
    3: (47.04, 5.82, 16.19, 0.95, 2.76, 6.73, 26.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -6.4369e-05, -4.37214e-07, -8.59583e-09, -5.13124e-10),
    8: (0.0, -1.5216e-05, -2.01862e-07, -1.84795e-08, -3.66927e-10),
}  # fmt: skip


def rows(d6, d14, d16, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (26.656, 1.25, (1.7725, 49.6)),  # 1
        (11.858, 6.18, None),
        (-48.48, 0.65, (1.6516, 58.5)),
        (27.41, 0.15, None),
        (19.712, 2.04, (2.00069, 25.5)),  # 5
        (39.893, d6, None),
        (12.302, 2.92, (1.55332, 71.7)),
        (-262.812, 1.0, None),
        (INF, 1.0, None),  # 9: stop
        (10.894, 2.78, (1.497, 81.5)),  # 10
        (57.069, 0.6, (1.91082, 35.3)),
        (9.11, 1.95, None),
        (51.299, 1.45, (1.65844, 50.9)),
        (-50.88, d14, None),
        (13.417, 2.34, (1.59282, 68.6)),  # 15
        (-130.546, d16, None),
        (29.191, 0.8, (1.58913, 61.1)),
        (9.511, 1.46, None),
        (-839.707, 3.42, (1.59551, 39.2)),
        (-9.442, 0.8, (1.83481, 42.7)),  # 20
        (158.727, 3.17, None),
        (38.364, 2.59, (1.6779, 55.3)),
        (-96.108, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11131829B2/example-1")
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

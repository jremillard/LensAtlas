"""US8004585B2/embodiment-10: zoom lens, 15 elements, 14.4 to 43.971 mm, f/3.61 to 5.34. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d25
    1: (14.4, 3.60857, 40.4086, 0.5, 3.4709, 11.8734, 20.865127),
    2: (25.1644, 4.53853, None, 9.2699, 2.7585, 6.559, 28.174066),
    3: (43.971, 5.34109, None, 18.8608, 3.8709, 2.6, 36.354787),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (2.89522, -1.2855e-04, -1.62009e-07, -5.76957e-09, 2.5561e-11),
}  # fmt: skip


def rows(d4, d10, d12, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (39.7502, 1.2, (1.84666, 23.8)),  # 1
        (23.3165, 0.01, (1.56732, 42.8)),
        (23.3165, 7.5379, (1.8042, 46.5)),
        (167.7501, d4, None),
        (42.9151, 0.7, (1.883, 40.8)),  # 5
        (9.0375, 4.4998, None),
        (-75.2354, 0.7, (1.8042, 46.5)),
        (22.0197, 0.15, None),
        (14.9686, 3.063, (1.84666, 23.8)),
        (-72.1031, d10, None),  # 10
        (-19.9718, 0.8, (1.8042, 46.5)),
        (-130.6187, d12, None),
        (INF, 0.8, None),  # 13: stop
        (-106.1096, 1.3496, (1.8042, 46.5)),
        (-42.0118, 0.15, None),  # 15
        (14.2324, 3.0212, (1.73636, 53.7)),
        (-15.8985, 0.01, (1.56732, 42.8)),
        (-15.8985, 0.8637, (1.82815, 30)),
        (140.7742, 6.4549, None),
        (50.6385, 0.8, (1.62041, 60.3)),  # 20
        (25.6381, 2.1144, None),
        (16.8812, 4.9527, (1.51443, 63.3)),
        (-8.036, 0.01, (1.56732, 42.8)),
        (-8.036, 0.8, (1.77823, 48.9)),
        (-32.9473, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-10")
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

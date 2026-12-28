"""US8514496B2/table-13: zoom lens, 14 elements, 18.6 to 130.98 mm, f/3.6 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d21, d26
    1: (18.6, 3.6, 38.66, 2.317, 18.258, 7.992, 38.306391),
    2: (69.99, 5.15, 11.17, 32.134, 6.382, 2.505, 62.12846),
    3: (130.98, 5.76, 6.05, 42.712, 1.903, 2.0, 71.485829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.523e-05, -7.489e-08, 1.938e-10, -8.848e-14),
    26: (0.0, 4.032e-05, 9.33e-08, 7.805e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (144.0, 1.8, (1.84666, 23.8)),  # 1
        (57.6, 7.73, (1.56384, 60.8)),
        (-800.0, 0.15, None),
        (50.63, 5.06, (1.8042, 46.5)),
        (157.605, d5, None),  # 5
        (254.957, 0.2, (1.52972, 42.7)),
        (139.0, 1.25, (1.83481, 42.7)),
        (12.181, 5.43, None),
        (-37.68, 1.22, (1.883, 40.8)),
        (48.983, 0.53, None),  # 10
        (28.598, 3.75, (1.84666, 23.8)),
        (-28.598, 0.65, None),
        (-19.783, 1.25, (1.7725, 49.6)),
        (-152.239, d14, None),
        (INF, 0.7, None),  # 15: stop
        (51.387, 2.4, (1.48749, 70.4)),
        (-51.387, 0.63, None),
        (27.0, 3.84, (1.48749, 70.4)),
        (-167.481, 0.7, None),
        (-36.572, 1.3, (1.60562, 43.7)),  # 20
        (330.0, d21, None),
        (17.929, 4.72, (1.4586, 90.2)),
        (-46.238, 1.96, None),
        (-136.11, 1.2, (1.79952, 42.2)),
        (12.448, 4.56, (1.58313, 59.5)),  # 25
        (-64.421, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514496B2/table-13")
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

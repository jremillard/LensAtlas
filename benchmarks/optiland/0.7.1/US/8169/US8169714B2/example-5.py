"""US8169714B2/example-5: zoom lens, 12 elements, 8.16 to 15.68 mm, f/4.08 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d21
    1: (8.16, 4.08, 55.95, 24.031, 17.323),
    2: (15.68, 5.77, 34.6, 1.5, 29.738),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (187.82, 1.683e-05, -1.173e-07, 4.407e-10, -5.779e-13, 0.0),
    2: (-0.988, -6.429e-05, 6.826e-08, -4.804e-09, 4.02e-11, -7.592e-14),
    3: (-0.6094, 4.891e-06, 1.699e-07, -2.416e-10, 5.664e-13, 0.0),
    4: (0.0, 1.132e-04, 4.594e-07, -3.55e-10, -8.878e-12, 0.0),
    20: (0.0, -1.53e-05, 7.722e-07, 2.27e-10, 1.883e-11, 0.0),
    21: (-3.326, 2.344e-05, 8.464e-07, -2.149e-09, 9.076e-11, 0.0),
}  # fmt: skip


def rows(d6, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (269.996, 2.5, (1.8061, 40.92)),  # 1
        (9.731, 8.809, None),
        (-30.47, 1.9, (1.5831, 59.38)),
        (62.995, 2.657, None),
        (24.49, 3.807, (1.8052, 25.42)),  # 5
        (226.586, d6, None),
        (55.084, 1.94, (1.5629, 50.41)),
        (-96.146, 3.921, None),
        (INF, 1.0, None),  # 9: stop
        (18.267, 2.365, (1.658, 47.78)),  # 10
        (18.806, 2.281, (1.6386, 33.83)),
        (349.721, 1.551, None),
        (21.858, 2.397, (1.4875, 70.23)),
        (-35.685, 0.9, (1.9037, 31.32)),
        (12.087, 7.638, (1.497, 81.54)),  # 15
        (-16.936, 0.2, None),
        (-32.946, 2.921, (1.6129, 37)),
        (-11.868, 1.0, (1.883, 40.76)),
        (54.435, 0.35, None),
        (22.777, 5.755, (1.5825, 59.32)),  # 20
        (-21.28, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8169714B2/example-5")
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

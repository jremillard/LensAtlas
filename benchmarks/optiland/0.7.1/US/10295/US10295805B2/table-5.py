"""US10295805B2/table-5: zoom lens, 16 elements, 11.25 to 17.7 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d17, d21, d28
    1: (11.25, 2.9, 52.7, 14.431, 1.898, 9.415, 37.720653),
    2: (14.0, 2.9, 45.2, 8.329, 8.022, 5.538, 41.214019),
    3: (17.7, 2.9, 38.2, 2.852, 13.852, 1.487, 46.993136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.895e-05, -1.099e-07, 3.083e-10, -4.884e-13, 3.526e-16),
    5: (-0.153, 6.699e-05, -3.709e-07, 1.726e-09, -6.625e-12, 0.0),
    27: (0.0, -2.12e-05, -1.343e-07, 9.204e-10, 6.746e-14, 5.515e-15),
    28: (0.0, 8.805e-06, -6.277e-08, 1.005e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d17, d21, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (243.216, 2.8, (1.6935, 53.2)),  # 1
        (26.713, 7.038, None),
        (227.332, 1.7, (1.72916, 54.7)),
        (21.689, 0.2, (1.52972, 42.7)),
        (23.963, 8.45, None),  # 5
        (-36.137, 1.972, (1.81, 35.4)),
        (-3310.327, 1.5, None),
        (58.989, 7.978, (1.5408, 47.2)),
        (-14.401, 2.0, (1.82, 46.6)),
        (-34.589, d10, None),  # 10
        (74.39, 5.32, (1.57269, 43.5)),
        (-19.012, 1.3, (1.82, 46.3)),
        (-59.238, 0.2, None),
        (84.857, 2.128, (1.55477, 48.7)),
        (-475.665, 2.722, None),  # 15
        (635.198, 2.497, (1.497, 81.6)),
        (-48.263, d17, None),
        (INF, 2.508, None),  # 18: stop
        (-38.807, 1.35, (1.804, 46.6)),
        (22.029, 4.837, (1.84666, 23.8)),  # 20
        (-845.682, d21, None),
        (21.126, 5.715, (1.43875, 95)),
        (-37.174, 0.243, None),
        (-75.44, 1.35, (1.84666, 23.8)),
        (31.97, 5.003, (1.497, 81.6)),  # 25
        (-40.122, 0.15, None),
        (195.221, 1.996, (1.51633, 64.1)),
        (-78.6, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10295805B2/table-5")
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

"""US9140882B2/example-1: zoom lens, 15 elements, 4.05 to 176.3 mm, f/2.92 to 6.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d24, d27
    1: (4.05, 2.92177, 44.95413, 0.89999, 35.8552, 5.90788, 3.85699),
    2: (10.8, 3.69237, 20.71051, 15.66279, 15.78868, 6.09366, 10.8457),
    3: (27.0015, 4.52356, 8.51524, 33.38828, 7.97902, 5.49573, 18.96913),
    4: (68.8, 5.02635, 3.37359, 48.83598, 3.51541, 5.49573, 23.46913),
    5: (176.29999, 6.13185, 1.29406, 57.34782, 1.85, 30.46324, 3.00164),
}

ASPHERES = {  # surface: K, A4, A6
    16: (0.3074, -1.17642e-04, -1.10244e-06),
    17: (0.0, -2.52399e-05, 8.16603e-07),
    21: (-3.703, 8.76599e-05, 1.38455e-05),
    22: (9.0, 3.16349e-05, 1.36321e-05),
}  # fmt: skip


def rows(d7, d14, d24, d27):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (203.3006, 1.8, (1.910822, 35.25)),  # 1
        (65.1862, 4.8, (1.49782, 82.57)),
        (-820.7729, 0.2, None),
        (78.2775, 3.1, (1.59319, 67.9)),
        (542.4719, 0.1, None),  # 5
        (46.5099, 3.4, (1.49782, 82.57)),
        (181.9339, d7, None),
        (133.0132, 1.1, (1.883, 40.66)),
        (7.6782, 4.55, None),
        (-29.9377, 0.9, (1.7725, 49.62)),  # 10
        (29.2422, 0.2, None),
        (15.4896, 4.4, (1.80518, 25.45)),
        (-14.1793, 1.0, (1.883, 40.66)),
        (142.5969, d14, None),
        (INF, 0.75, None),  # 15: stop
        (9.8656, 2.4, (1.592014, 67.02)),
        (-99.2236, 0.2, None),
        (8.1763, 2.4, (1.49782, 82.57)),
        (-338.7212, 0.9, (1.834, 37.18)),
        (6.5839, 1.76, None),  # 20
        (14.4704, 1.7, (1.6935, 53.2)),
        (-101.46, 1.7137, None),
        (58.9827, 0.8, (1.83481, 42.73)),
        (21.3624, d24, None),
        (15.2939, 2.0, (1.48749, 70.32)),  # 25
        (-41.9992, 0.8, (1.801, 34.92)),
        (-1222.1037, d27, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.39, None),
        (INF, 0.5, (1.5168, 63.88)),  # 30
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9140882B2/example-1")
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

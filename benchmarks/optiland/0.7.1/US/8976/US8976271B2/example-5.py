"""US8976271B2/example-5: zoom lens, 14 elements, 3.86 to 215 mm, f/2.87 to 7.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d26
    1: (3.86, 2.87, 40.81, 0.78, 31.86, 19.63, 2.01, 5.98, 8.08),
    2: (10.55, 5.0, 20.17, 12.45, 8.45, 14.64, 1.51, 13.07, 13.19),
    3: (78.7, 6.0, 2.82, 57.12, 4.52, 2.19, 3.85, 11.05, 26.82),
    4: (215.0, 7.07, 0.95, 66.1, 1.5, 1.5, 4.17, 33.06, 8.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-2.4158, 7.89141e-05, -3.47105e-07, 6.16247e-09, -4.91024e-11),
    16: (-18956000000.0, 2.26087e-05, 1.86093e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (108.139, 1.8, (1.72047, 34.7)),  # 1
        (46.878, 5.4, (1.497, 81.5)),
        (-948.122, 0.18, None),
        (51.472, 3.98, (1.59282, 68.6)),
        (280.522, d5, None),  # 5
        (142.83, 0.95, (1.883, 40.8)),
        (9.035, 3.88, None),
        (417.772, 0.8, (1.804, 46.6)),
        (19.875, 1.94, None),
        (-96.447, 0.7, (1.804, 46.6)),  # 10
        (62.883, 0.2, None),
        (19.599, 2.0, (1.94595, 18)),
        (111.879, d13, None),
        (INF, d14, None),  # 14: stop
        (12.943, 3.29, (1.55332, 71.7)),  # 15
        (-54545.449, 0.2, None),
        (13.671, 2.52, (1.43875, 94.9)),
        (-123.226, 0.32, None),
        (17.759, 0.6, (1.834, 37.2)),
        (9.367, d20, None),  # 20
        (21.415, 0.7, (1.90366, 31.3)),
        (8.94, 2.68, (1.59276, 40.1)),
        (60.355, d23, None),
        (21.419, 2.14, (1.49796, 81.5)),
        (-51.928, 0.6, (2.00069, 25.5)),  # 25
        (-99.982, d26, None),
        (INF, 0.3, (1.51633, 64.1)),
        (INF, 0.47, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.52, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8976271B2/example-5")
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

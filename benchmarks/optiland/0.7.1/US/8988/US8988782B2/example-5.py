"""US8988782B2/example-5: zoom lens, 8 elements, 3.69 to 22.6 mm, f/2.88 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.88, 41.8, 16.49, 0.85, 1.81, 4.31),
    2: (12.68, 4.48, 16.99, 2.3, 9.43, 3.42, 4.5),
    3: (22.6, 6.08, 9.73, 0.54, 11.78, 12.87, 3.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (20849.6, -1.48263e-04, 3.38776e-06, -5.78204e-08, 3.03175e-10),
    2: (-1.72158, 9.21392e-04, -1.50267e-05, 3.16069e-07, -7.24765e-09),
    6: (-0.26333, -2.3139e-04, -1.43472e-05, 1.90977e-06, -2.43012e-07),
    7: (26221.5, 4.46263e-04, -6.27347e-06, 1.1837e-06, -2.6506e-07),
    12: (0.10366, -1.00949e-04, -2.14546e-05, 4.67602e-07, -1.22743e-07),
    17: (12.8187, 3.17859e-04, -1.23295e-05, 6.23264e-07, -1.10328e-08),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-1009.011, 0.7, (1.85135, 40.1)),  # 1
        (4.613, 2.28, None),
        (10.086, 1.4, (2.14352, 17.8)),
        (18.318, d4, None),
        (INF, -0.3, None),  # 5
        (6.727, 1.82, (1.83441, 37.3)),
        (-598.304, 0.2, None),
        (7.165, 0.89, (1.497, 81.5)),
        (24.074, 0.4, (1.92286, 20.9)),
        (4.957, 1.13, None),  # 10
        (-26.844, 0.96, (1.55332, 71.7)),
        (-5.99, 0.5, None),
        (INF, d13, None),  # 13: stop
        (33.937, 0.7, (1.48749, 70.2)),
        (11.087, d15, None),  # 15
        (19.516, 1.58, (1.58313, 59.4)),
        (-28.181, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.15, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8988782B2/example-5")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

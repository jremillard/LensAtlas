"""US8351130B2/embodiment-4: zoom lens, 10 elements, 4.81 to 21.57 mm, f/2.07 to 3.4. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17, d19, d21
    1: (4.81, 2.07, 35.95, 0.7, 34.03, 17.38, 5.52, 0.87, 6.94),
    2: (10.55, 2.98, 20.17, 9.02, 19.23, 8.75, 2.68, 10.19, 11.87),
    3: (99.99, 6.0, 2.22, 60.25, 1.49, 2.12, 18.94, 17.27, 5.68),
    4: (5.97, 2.37, 32.98, 0.65, 30.05, 13.34, 4.59, 3.96, 7.63),
    5: (21.57, 3.4, 10.19, 29.84, 7.68, 10.16, 4.5, 15.43, 13.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-9.59704, 1.35033e-07, -8.96886e-10, 3.50282e-12),
    11: (-1.72566, 1.81602e-04, -1.20965e-07, 6.95581e-09),
    12: (2413.31, 1.1666e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (54.857, 1.3, (1.8061, 33.3)),  # 1
        (37.83, 4.5, (1.497, 81.5)),
        (-141.341, d3, None),
        (58.929, 0.8, (1.883, 40.8)),
        (9.135, 4.7, None),  # 5
        (-38.148, 0.7, (1.83481, 42.7)),
        (48.83, 0.2, None),
        (19.201, 2.0, (1.94595, 18)),
        (85.832, d9, None),
        (INF, d10, None),  # 10: stop
        (9.165, 4.0, (1.58313, 59.4)),
        (-399.369, 1.08, None),
        (21.313, 0.7, (1.84666, 23.9)),
        (9.387, 1.5, None),
        (62.005, 2.5, (1.48749, 70.2)),  # 15
        (-13.852, 0.3, None),
        (INF, d17, None),
        (-51.666, 1.0, (1.48749, 70.2)),
        (21.049, d19, None),
        (15.276, 2.0, (1.48749, 70.2)),  # 20
        (679.825, d21, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8351130B2/embodiment-4")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

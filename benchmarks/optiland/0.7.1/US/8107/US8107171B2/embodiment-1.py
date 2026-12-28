"""US8107171B2/embodiment-1: zoom lens, 12 elements, 5.12 to 68.25 mm, f/3.21 to 6.08. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (5.12, 3.21, 37.59, 0.95, 15.79, 1.9, 2.51, 5.52),
    2: (17.53, 4.62, 12.51, 11.54, 4.21, 2.57, 3.39, 12.48),
    3: (68.25, 6.08, 3.2, 25.33, 0.71, 3.04, 18.85, 5.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.12918, 7.09263e-04, 1.64697e-05, -3.81294e-07, 1.794016e-08),
    12: (-1.22101, 4.95648e-05, 7.55352e-06, 3.03893e-06, -1.83896e-07),
    13: (-136.363, 9.00236e-07, 2.00697e-05, 2.2007e-06, -1.36759e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (47.198, 0.9, (1.84666, 23.9)),  # 1
        (28.488, 2.5, (1.497, 81.5)),
        (539.546, 0.2, None),
        (27.858, 1.95, (1.6968, 55.5)),
        (130.634, d5, None),  # 5
        (-142.993, 1.03, (1.85135, 40.1)),
        (5.724, 2.27, None),
        (-32.718, 0.6, (1.804, 46.6)),
        (20.754, 0.2, None),
        (10.63, 1.4, (1.94595, 18)),  # 10
        (41.156, d11, None),
        (7.79, 1.4, (1.58313, 59.4)),
        (-42.498, 0.92, None),
        (INF, 1.48, None),  # 14: stop
        (14.621, 0.6, (1.94595, 18)),  # 15
        (7.752, 0.51, None),
        (38.232, 1.45, (1.60311, 60.6)),
        (-10.112, d18, None),
        (-22.588, 0.5, (1.48749, 70.2)),
        (23.874, d20, None),  # 20
        (15.072, 2.0, (1.6968, 55.5)),
        (-42.895, 0.6, (1.72825, 28.5)),
        (240.459, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.9, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8107171B2/embodiment-1")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

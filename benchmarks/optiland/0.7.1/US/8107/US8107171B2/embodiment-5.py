"""US8107171B2/embodiment-5: zoom lens, 12 elements, 5 to 68.25 mm, f/2.81 to 6.09. Optiland 0.7.1.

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
    1: (5.0, 2.81, 38.44, 0.77, 15.75, 0.9, 0.97, 8.66),
    2: (19.47, 4.43, 11.27, 10.33, 3.45, 3.05, 3.81, 16.16),
    3: (68.25, 6.09, 3.22, 23.12, 0.67, 5.01, 22.48, 8.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.05658, 7.06913e-04, 2.3977e-05, -8.48244e-07, 4.56287e-08),
    12: (-2.03441, 1.3342e-04, -6.93158e-06, 2.29951e-06, -1.67742e-07),
    13: (107.246, 1.3584e-04, -4.17686e-06, 2.16787e-06, -1.60151e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (46.098, 0.9, (1.84666, 23.9)),  # 1
        (28.596, 2.5, (1.497, 81.5)),
        (863.149, 0.2, None),
        (29.894, 1.95, (1.6968, 55.5)),
        (179.501, d5, None),  # 5
        (657.168, 1.0, (1.85135, 40.1)),
        (5.851, 2.49, None),
        (-24.233, 0.6, (1.804, 46.6)),
        (18.877, 0.2, None),
        (10.867, 1.4, (1.94595, 18)),  # 10
        (47.319, d11, None),
        (8.081, 1.4, (1.58313, 59.4)),
        (-64.258, 0.92, None),
        (INF, 1.48, None),  # 14: stop
        (14.608, 0.6, (1.94595, 18)),  # 15
        (7.956, 0.47, None),
        (32.856, 1.45, (1.60311, 60.6)),
        (-10.086, d18, None),
        (-25.588, 0.5, (1.5924, 68.3)),
        (33.781, d20, None),  # 20
        (17.34, 2.0, (1.6968, 55.5)),
        (-56.56, 0.6, (1.76182, 26.5)),
        (-385.476, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8107171B2/embodiment-5")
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

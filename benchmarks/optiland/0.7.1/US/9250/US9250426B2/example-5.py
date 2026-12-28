"""US9250426B2/example-5: zoom lens, 17 elements, 4.25 to 213.01 mm, f/1.65 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d15, d23, d28
    1: (4.25, 1.65, 35.2, 0.55, 34.29, 7.59, 4.32),
    2: (71.59, 5.95, 2.4, 30.02, 4.82, 1.81, 10.1),
    3: (213.01, 6.5, 0.81, 34.04, 0.8, 11.31, 0.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -3.07742e-05, 3.73797e-08, -9.05237e-10, 3.99687e-12),
    19: (0.0, 1.08386e-05, 2.62614e-08, 0.0, 0.0),
    24: (0.0, -4.39913e-05, -2.61254e-07, 1.43198e-08, -1.35657e-10),
}  # fmt: skip


def rows(d7, d15, d23, d28):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (48.337, 1.3, (2.00069, 25.5)),  # 1
        (35.864, 7.13, (1.43875, 94.9)),
        (-2962.152, 0.1, None),
        (38.914, 3.0, (1.497, 81.5)),
        (81.708, 0.1, None),  # 5
        (31.764, 3.49, (1.49741, 81.5)),
        (82.659, d7, None),
        (74.736, 0.45, (2.001, 29.1)),
        (6.188, 3.0, None),
        (-26.341, 1.52, (1.95906, 17.5)),  # 10
        (-10.361, 0.4, (2.001, 29.1)),
        (27.305, 0.1, None),
        (15.129, 2.29, (1.95906, 17.5)),
        (-23.933, 0.4, (2.001, 29.1)),
        (99.734, d15, None),  # 15
        (INF, 0.8, None),
        (INF, 1.5, None),  # 17: stop
        (28.642, 2.05, (1.76802, 49.2)),
        (-146.61, 0.1, None),
        (35.035, 3.18, (1.43875, 94.9)),  # 20
        (-32.705, 0.1, None),
        (83.358, 0.6, (2.001, 28.5)),
        (34.579, d23, None),
        (27.633, 2.31, (1.55332, 71.7)),
        (-35.86, 0.1, None),  # 25
        (19.785, 0.5, (1.95906, 17.5)),
        (13.686, 2.87, (1.43875, 94.9)),
        (-35.518, d28, None),
        (-28.785, 0.5, (1.97454, 31.7)),
        (8.686, 3.03, None),  # 30
        (37.804, 1.5, (1.77271, 25.4)),
        (-12.366, 0.5, None),
        (INF, 2.2, (1.516, 64.2)),
        (INF, 3.89, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9250426B2/example-5")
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

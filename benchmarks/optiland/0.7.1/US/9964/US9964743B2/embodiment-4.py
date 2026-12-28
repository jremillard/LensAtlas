"""US9964743B2/embodiment-4: zoom lens, 13 elements, 4 to 10.42 mm, f/1.6 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d14, d19, d22
    1: (4.0, 1.6, 36.87, 0.56, 36.86, 12.85, 9.01),
    2: (39.11, 2.8, 4.39, 25.48, 5.57, 10.61, 17.63),
    3: (160.0, 5.0, 1.07, 31.71, 1.79, 22.48, 3.31),
    4: (10.42, 2.4, 16.06, 13.02, 17.46, 15.23, 13.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.267885, -3.58308e-05, -7.82696e-08, -9.17088e-10),
    16: (-1.98824, 4.28658e-05, -1.29362e-07, 0.0),
    20: (-3.20117, 5.14241e-05, -3.01652e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (63.28, 1.25, (1.85478, 24.8)),  # 1
        (38.238, 4.96, (1.497, 81.5)),
        (281.483, 0.15, None),
        (40.684, 3.66, (1.59522, 67.7)),
        (162.362, 0.1, None),  # 5
        (34.31, 2.65, (1.59522, 67.7)),
        (71.759, d7, None),
        (91.52, 0.45, (2.001, 29.1)),
        (7.681, 3.94, None),
        (-35.331, 0.4, (2.001, 29.1)),  # 10
        (24.848, 0.12, None),
        (15.267, 3.65, (1.95906, 17.5)),
        (-14.528, 0.4, (2.001, 29.1)),
        (85.889, d14, None),
        (11.636, 3.49, (1.58313, 59.4)),  # 15
        (-62.849, 0.1, None),
        (16.494, 0.55, (1.85478, 24.8)),
        (10.756, 2.84, None),
        (INF, d19, None),  # 19: stop
        (15.578, 3.07, (1.55332, 71.7)),  # 20
        (-10.721, 0.5, (1.85478, 24.8)),
        (-17.684, d22, None),
        (60.499, 0.5, (1.7725, 49.6)),
        (16.528, 0.5, None),
        (INF, 1.44, (1.515, 70)),  # 25
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9964743B2/embodiment-4")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

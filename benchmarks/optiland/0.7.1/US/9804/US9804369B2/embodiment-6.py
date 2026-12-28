"""US9804369B2/embodiment-6: zoom lens, 12 elements, 4.85 to 130.72 mm, f/1.65 to 4. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d19, d22
    1: (4.85, 1.65, 33.83, 0.6, 30.77, 12.18, 7.95),
    2: (44.37, 3.58, 4.19, 24.67, 6.69, 4.07, 16.06),
    3: (130.72, 4.0, 1.42, 29.96, 1.41, 18.08, 2.05),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7
    16: (-0.99841, 1.84306e-06, 0.0, 2.0087e-06, 0.0, 1.10851e-08),
    17: (-14.3239, 2.84299e-06, 0.0, 3.54144e-06, 0.0, -1.14178e-08),
}  # fmt: skip


def rows(d7, d14, d19, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (60.317, 1.25, (1.85478, 24.8)),  # 1
        (35.901, 5.76, (1.497, 81.5)),
        (324.865, 0.15, None),
        (38.164, 3.78, (1.497, 81.5)),
        (129.226, 0.1, None),  # 5
        (33.475, 2.83, (1.6968, 55.5)),
        (75.447, d7, None),
        (43.553, 0.5, (2.001, 29.1)),
        (6.525, 3.36, None),
        (-22.286, 0.45, (1.83481, 42.7)),  # 10
        (24.635, 0.51, None),
        (14.889, 2.14, (1.95906, 17.5)),
        (-44.025, 0.45, (1.91082, 35.3)),
        (83.683, d14, None),
        (INF, 1.0, None),  # 15: stop
        (10.746, 4.81, (1.58313, 59.5)),
        (-29.106, 1.34, None),
        (19.418, 0.5, (2.00069, 25.5)),
        (10.168, d19, None),
        (18.284, 3.84, (1.60311, 60.6)),  # 20
        (-10.896, 0.5, (2.00069, 25.5)),
        (-18.746, d22, None),
        (INF, 1.5, (1.515, 70)),
        (INF, 3.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9804369B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

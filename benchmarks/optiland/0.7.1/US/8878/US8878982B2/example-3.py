"""US8878982B2/example-3: zoom lens, 13 elements, 4.61 to 45.93 mm, f/1.44 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d21, d24
    1: (4.61, 1.44, 27.02, 0.8, 11.0, 12.39, 5.37, 1.5),
    2: (18.75, 2.6, 6.86, 15.28, 4.99, 3.93, 2.63, 4.24),
    3: (45.93, 3.0, 2.8, 20.37, 2.0, 1.83, 5.37, 1.5),
}

ASPHERES = {  # surface: K, A5, A6, A7
    13: (-10.03, -1.652e-05, 0.0, -1.54e-07),
    14: (-4.603, -1.234e-05, 0.0, 7.228e-08),
}  # fmt: skip


def rows(d5, d11, d12, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (32.931, 1.2, (1.84666, 23.9)),  # 1
        (18.332, 3.76, (1.60311, 60.6)),
        (84.348, 0.25, None),
        (23.8, 2.44, (1.804, 46.6)),
        (88.718, d5, None),  # 5
        (35.178, 0.65, (1.883, 40.8)),
        (5.8, 3.29, None),
        (-18.336, 0.6, (1.60311, 60.6)),
        (18.548, 0.2, None),
        (11.368, 1.48, (1.94595, 18)),  # 10
        (29.301, d11, None),
        (INF, d12, None),  # 12: stop
        (22.72, 2.69, (1.72903, 54)),
        (-15.316, 0.3, None),
        (-50.081, 0.87, (1.84666, 23.9)),  # 15
        (24.256, 0.86, None),
        (17.077, 4.35, (1.48749, 70.2)),
        (-11.272, 1.8, None),
        (-33.506, 1.49, (1.84666, 23.9)),
        (-12.298, 0.6, (1.60311, 60.6)),  # 20
        (10.427, d21, None),
        (12.998, 3.79, (1.804, 46.6)),
        (-8.716, 0.87, (1.92286, 18.9)),
        (-33.809, d24, None),
        (INF, 1.94, (1.51633, 64.1)),  # 25
        (INF, 4.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8878982B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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

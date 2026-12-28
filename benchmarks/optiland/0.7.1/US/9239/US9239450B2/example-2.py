"""US9239450B2/example-2: zoom lens, 13 elements, 3.3 to 31.94 mm, f/1.85 to 2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d23, d26
    1: (3.3, 1.85, 38.62, 0.7, 24.24, 5.54, 4.61),
    2: (8.17, 2.19, 14.09, 13.05, 11.88, 2.72, 7.43),
    3: (31.94, 2.47, 3.23, 23.16, 1.77, 2.78, 7.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (-0.87048, 2.14356e-05, 3.89318e-07, -5.07624e-09),
    22: (-0.232538, -1.48468e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (-117.473, 1.5, (1.84666, 23.9)),  # 1
        (33.394, 2.52, None),
        (1145.825, 2.56, (1.60311, 60.6)),
        (-76.822, 0.16, None),
        (37.601, 3.23, (1.804, 46.6)),  # 5
        (-159.216, 0.14, None),
        (32.254, 2.53, (1.7725, 49.6)),
        (439.187, d8, None),
        (219.534, 0.8, (1.83481, 42.7)),
        (6.785, 2.23, None),  # 10
        (103.316, 0.7, (1.834, 37.2)),
        (13.379, 1.93, None),
        (-12.907, 0.6, (1.834, 37.2)),
        (-228.826, 0.3, None),
        (30.515, 2.01, (1.92286, 18.9)),  # 15
        (-21.407, d16, None),
        (INF, 2.44, None),  # 17: stop
        (9.904, 2.85, (1.58313, 59.4)),
        (-114.14, 5.02, None),
        (-45.962, 0.7, (1.76182, 26.5)),  # 20
        (11.565, 0.19, None),
        (14.042, 2.27, (1.58313, 59.4)),
        (-20.617, d23, None),
        (10.108, 2.97, (1.51742, 52.4)),
        (-13.034, 0.7, (1.92286, 18.9)),  # 25
        (-29.799, d26, None),
        (INF, 2.16, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9239450B2/example-2")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

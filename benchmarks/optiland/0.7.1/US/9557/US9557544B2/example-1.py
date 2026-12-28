"""US9557544B2/example-1: zoom lens, 7 elements, 2.22 to 7.6 mm, f/1.44 to 2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14
    1: (2.22, 1.44, 47.5, 13.27, 2.65),
    2: (4.21, 1.9, 22.0, 5.53, 4.87),
    3: (7.6, 2.68, 11.9, 1.67, 8.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.478616, -3.92885e-04, -2.50594e-05, 1.85523e-06, -1.48911e-07),
    9: (0.0, 4.02576e-04, -5.57126e-05, 4.9204e-06, -2.94804e-07),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (101.633, 0.4, (1.83481, 42.7)),  # 1
        (13.074, 0.94, None),
        (-17.693, 0.4, (1.804, 46.6)),
        (5.773, 1.12, None),
        (8.244, 0.89, (1.95906, 17.5)),  # 5
        (16.752, d6, None),
        (INF, -0.5, None),  # 7: stop
        (6.326, 2.14, (1.6935, 53.2)),
        (-23.836, 0.18, None),
        (7.338, 1.72, (1.7725, 49.6)),  # 10
        (-50.974, 0.45, (1.84666, 23.9)),
        (3.999, 1.06, None),
        (8.681, 2.18, (1.6968, 55.5)),
        (-10.775, d14, None),
        (INF, 0.8, (1.51, 60)),  # 15
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9557544B2/example-1")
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

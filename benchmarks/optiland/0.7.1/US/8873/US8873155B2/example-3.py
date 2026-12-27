"""US8873155B2/example-3: zoom lens, 11 elements, 6.2 to 29.86 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d12, d19, d21
    1: (6.2, 1.85, 37.11, 0.4, 20.57, 1.59, 4.0, 5.97),
    2: (13.63, 2.3, None, 9.23, 7.08, 1.74, 5.36, 8.76),
    3: (29.86, 2.88, None, 18.87, 2.85, 0.6, 13.69, 7.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.142878, -1.25915e-04, -3.49292e-07, -7.40222e-08, 0.0),
    14: (0.0, 1.33133e-04, -3.3408e-06, -1.70725e-08, 0.0),
    15: (0.113028, 1.1721e-04, -2.728e-06, 9.52315e-08, 0.0),
    20: (0.0, -5.2269e-05, -4.69782e-07, 4.14261e-08, -1.55541e-10),
    21: (0.0, -7.74213e-05, -3.72845e-07, 4.05018e-08, 0.0),
}  # fmt: skip


def rows(d3, d11, d12, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (30.651, 0.95, (1.92286, 18.9)),  # 1
        (21.617, 4.33, (1.83481, 42.7)),
        (121.208, d3, None),
        (62.677, 0.7, (1.7725, 49.6)),
        (9.091, 2.45, None),  # 5
        (17.177, 0.7, (1.7725, 49.6)),
        (11.108, 3.33, None),
        (-29.145, 0.7, (1.48749, 70.2)),
        (84.91, 0.2, None),
        (15.49, 1.27, (1.95906, 17.5)),  # 10
        (26.324, d11, None),
        (INF, d12, None),  # 12: stop
        (10.918, 2.94, (1.7725, 49.5)),
        (-33.882, 0.33, None),
        (12.812, 2.22, (1.55332, 71.7)),  # 15
        (83.724, 0.75, (1.84666, 23.8)),
        (7.166, 1.8, None),
        (-15.794, 1.6, (1.497, 81.5)),
        (-9.238, d19, None),
        (15.678, 1.97, (1.76802, 49.2)),  # 20
        (46.933, d21, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8873155B2/example-3")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

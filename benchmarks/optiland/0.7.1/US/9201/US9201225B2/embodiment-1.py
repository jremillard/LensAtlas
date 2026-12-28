"""US9201225B2/embodiment-1: zoom lens, 7 elements, 5.05 to 18.25 mm, f/1.91 to 5.85. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d13, d15
    1: (5.05, 1.91, 33.73, 3.5, 11.5, 3.34, 2.9),
    2: (10.29, 4.09, 20.63, 5.28, 0.5, 10.13, 2.8),
    3: (18.25, 5.85, 11.99, 1.42, 0.5, 20.32, 2.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -2.24468e-04, 6.41337e-06, -5.15297e-08, -2.13056e-10),
    2: (-2.26664, 9.33605e-04, -2.01163e-05, 9.37294e-07, -1.63131e-08),
    6: (-0.120723, -1.0787e-04, 1.70602e-06, 7.62863e-08, 1.7134e-08),
    7: (2327.95, 1.21576e-04, 2.00095e-06, 6.73308e-07, -1.26149e-08),
}  # fmt: skip


def rows(d4, d5, d13, d15):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-89882.247, 1.1, (1.84954, 40.1)),  # 1
        (5.48, 2.21, None),
        (10.461, 1.6, (1.94595, 18)),
        (21.049, d4, None),
        (INF, d5, None),  # 5: stop
        (6.649, 2.3, (1.7433, 49.3)),
        (195.77, 0.17, None),
        (5.668, 1.65, (1.51633, 64.1)),
        (40.094, 0.5, (1.80518, 25.4)),
        (3.904, 2.64, None),  # 10
        (12.109, 1.4, (1.72, 50.2)),
        (397.545, 0.29, None),
        (INF, d13, None),
        (13.22, 1.7, (1.48749, 70.2)),
        (-333.999, d15, None),  # 15
        (INF, 0.84, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9201225B2/embodiment-1")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

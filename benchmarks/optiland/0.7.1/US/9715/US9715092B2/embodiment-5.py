"""US9715092B2/embodiment-5: zoom lens, 10 elements, 1.84 to 18.37 mm, f/1.6 to 4.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18
    1: (1.84, 1.6, 82.0, 49.61, 1.5, 2.12),
    2: (3.07, 1.84, 80.99, 28.26, 2.38, 4.17),
    3: (18.37, 4.9, 12.44, 1.5, 8.32, 28.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0201725, -1.22434e-05, 1.06289e-07, -8.40518e-09, 7.12164e-11),
    11: (0.0, 2.05184e-04, 9.17735e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (39.696, 1.3, (1.7725, 49.6)),  # 1
        (13.243, 4.05, None),
        (24.861, 0.9, (1.7725, 49.6)),
        (9.367, 8.71, None),
        (-24.039, 0.65, (1.6968, 55.5)),  # 5
        (30.885, 0.15, None),
        (21.828, 1.94, (1.95906, 17.5)),
        (80.313, d8, None),
        (INF, 1.0, None),  # 9: stop
        (10.84, 5.97, (1.6935, 53.2)),  # 10
        (23.629, 2.02, None),
        (22.054, 0.4, (1.85478, 24.8)),
        (9.602, 4.23, (1.497, 81.5)),
        (-14.229, 0.15, None),
        (14.108, 1.54, (1.497, 81.5)),  # 15
        (48.947, d16, None),
        (-92.066, 0.7, (1.6968, 55.5)),
        (14.722, d18, None),
        (12.665, 2.57, (1.497, 81.5)),
        (-46.851, 2.0, None),  # 20
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715092B2/embodiment-5")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

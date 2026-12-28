"""US7589908B2/example-7: zoom lens, 12 elements, 4.1 to 64 mm, f/1.85 to 3. Optiland 0.7.1.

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
    1: (4.1, 1.85, 33.19, 0.7, 19.8, 0.89, 7.57, 3.26),
    2: (15.76, 2.7, 9.65, 12.89, 4.83, 2.96, 2.03, 8.8),
    3: (64.0, 3.0, 2.4, 20.08, 0.71, 2.55, 8.98, 1.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.06924, 1.83141e-05, 9.64183e-07, -1.79063e-08),
    13: (-1.28413, 1.34906e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (34.284, 1.1, (1.84666, 23.9)),  # 1
        (20.765, 4.6, (1.48749, 70.2)),
        (-832.849, 0.18, None),
        (20.562, 3.15, (1.6968, 55.5)),
        (70.585, d5, None),  # 5
        (53.905, 0.7, (1.883, 40.8)),
        (5.215, 2.4, None),
        (-16.257, 0.6, (1.713, 53.9)),
        (14.812, 0.6, None),
        (11.511, 1.4, (1.94595, 18)),  # 10
        (53.886, d11, None),
        (11.003, 2.9, (1.48749, 70.2)),
        (-23.455, 1.3, None),
        (INF, 2.2, None),  # 14: stop
        (479.434, 0.6, (1.80518, 25.4)),  # 15
        (14.443, 0.3, None),
        (39.539, 1.6, (1.6968, 55.5)),
        (-18.726, d18, None),
        (18.925, 1.2, (1.48749, 70.2)),
        (24.426, d20, None),  # 20
        (14.604, 2.0, (1.6968, 55.5)),
        (-12.287, 0.55, (1.84666, 23.9)),
        (-36.037, d23, None),
        (INF, 3.0, (1.51633, 64.1)),
        (INF, 0.78, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7589908B2/example-7")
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

"""US7589908B2/example-5: zoom lens, 11 elements, 4 to 68.21 mm, f/1.85 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.0, 1.85, 33.83, 0.7, 20.46, 7.61, 4.65),
    2: (15.08, 2.7, 10.08, 13.26, 5.84, 3.11, 9.15),
    3: (68.21, 3.0, 2.25, 21.44, 0.7, 10.42, 1.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.126901, 1.9301e-05, -1.43378e-07, 1.26891e-08),
    13: (-3.77645, 1.74602e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (46.51, 1.15, (1.84666, 23.9)),  # 1
        (23.512, 4.85, (1.48749, 70.2)),
        (-135.657, 0.15, None),
        (20.748, 3.05, (1.7725, 49.6)),
        (60.159, d5, None),  # 5
        (57.389, 0.7, (1.883, 40.8)),
        (5.314, 2.45, None),
        (-22.65, 0.6, (1.788, 47.4)),
        (12.875, 0.6, None),
        (10.977, 1.4, (1.92286, 18.9)),  # 10
        (76.541, d11, None),
        (10.578, 2.7, (1.54293, 70.5)),
        (-49.75, 1.4, None),
        (INF, 2.13, None),  # 14: stop
        (39.463, 0.6, (2.0033, 28.3)),  # 15
        (10.885, 0.3, None),
        (19.201, 1.6, (1.7725, 49.6)),
        (-37.845, d18, None),
        (14.69, 2.0, (1.6516, 58.5)),
        (-10.227, 0.55, (1.80809, 22.8)),  # 20
        (-21.532, d21, None),
        (INF, 2.5, (1.51633, 64.1)),
        (INF, 2.09, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7589908B2/example-5")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

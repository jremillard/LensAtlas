"""US8792047B2/example-2: zoom lens, 13 elements, 4.42 to 125.99 mm, f/3.5 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d20, d22, d25
    1: (4.42, 3.5, 37.01, 0.78, 29.71, 8.9, 2.15, 4.7, 7.03),
    2: (15.43, 5.1, 14.09, 15.73, 10.3, 1.1, 8.47, 5.47, 10.65),
    3: (125.99, 5.98, 1.76, 56.38, 0.93, 0.51, 10.63, 12.64, 6.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.178888, -4.01546e-06, 1.73083e-06, 1.75668e-08, 2.62605e-10),
    14: (-66.7199, 1.2746e-04, 3.44802e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (101.721, 1.3, (1.8061, 33.3)),  # 1
        (44.521, 4.58, (1.497, 81.5)),
        (-554.834, 0.18, None),
        (43.808, 3.44, (1.60311, 60.6)),
        (224.609, d5, None),  # 5
        (132.874, 0.7, (1.83481, 42.7)),
        (8.358, 4.65, None),
        (-32.141, 0.55, (1.7725, 49.6)),
        (26.5, 0.2, None),
        (16.536, 1.99, (1.92286, 18.9)),  # 10
        (79.59, d11, None),
        (INF, d12, None),  # 12: stop
        (9.519, 3.03, (1.55332, 71.7)),
        (-67.52, 2.3, None),
        (24.912, 0.55, (1.64769, 33.8)),  # 15
        (8.916, 0.28, None),
        (12.394, 0.5, (1.84666, 23.9)),
        (9.266, 1.9, (1.51633, 64.1)),
        (-29.706, 0.3, None),
        (INF, d20, None),  # 20
        (-39.092, 0.7, (1.48749, 70.2)),
        (12.666, d22, None),
        (17.121, 2.88, (1.83481, 42.7)),
        (-22.608, 0.45, (1.94595, 18)),
        (-64.627, d25, None),  # 25
        (INF, 0.6, (1.51633, 64.1)),
        (INF, 1.01, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8792047B2/example-2")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US9715092B2/embodiment-6: zoom lens, 10 elements, 1.94 to 9.71 mm, f/1.6 to 3.5. Optiland 0.7.1.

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
    1: (1.94, 1.6, None, 27.47, 1.5, 3.16),
    2: (2.74, 1.76, None, 17.71, 3.27, 3.67),
    3: (9.71, 3.5, 23.68, 1.5, 12.22, 14.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.198402, -5.14881e-05, 8.07605e-09, 1.00915e-09, -6.08754e-12),
    11: (0.0, 9.74683e-05, -2.01144e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (31.302, 1.3, (1.788, 47.4)),  # 1
        (12.687, 5.24, None),
        (35.463, 0.9, (1.788, 47.4)),
        (7.891, 9.33, None),
        (-18.952, 0.55, (1.755, 52.3)),  # 5
        (23.066, 0.15, None),
        (19.962, 1.75, (1.95906, 17.5)),
        (455.674, d8, None),
        (INF, 1.0, None),  # 9: stop
        (14.477, 5.55, (1.6935, 53.2)),  # 10
        (-45.648, 3.22, None),
        (46.602, 0.45, (1.84666, 23.8)),
        (10.603, 3.14, (1.497, 81.5)),
        (-18.163, 0.15, None),
        (247.748, 1.21, (1.497, 81.5)),  # 15
        (-28.226, d16, None),
        (-51.679, 0.8, (1.7725, 49.6)),
        (95.706, d18, None),
        (15.297, 2.66, (1.497, 81.5)),
        (-38.203, 2.0, None),  # 20
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715092B2/embodiment-6")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

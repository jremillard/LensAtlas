"""US9715092B2/embodiment-10: zoom lens, 11 elements, 1.71 to 8.56 mm, f/1.6 to 3.5. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d8, d19, d21
    1: (1.71, 1.6, None, 33.11, 1.67, 3.39),
    2: (2.77, 1.89, None, 17.98, 1.59, 5.62),
    3: (8.56, 3.5, 26.73, 1.47, 1.63, 17.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-0.0883459, -1.14811e-04, 5.57176e-07, 2.19466e-09, 0.0, 0.0),
    11: (2.36941, 6.74315e-05, 1.67148e-06, -1.66281e-09, 0.0, 0.0),
    20: (0.0, -1.30255e-03, -1.07107e-06, -1.06843e-06, 1.84286e-08, 2.99759e-09),
    21: (0.0, -1.0911e-03, 5.67614e-06, -1.31367e-06, 5.79101e-08, 2.23959e-09),
}  # fmt: skip


def rows(d8, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (33.691, 1.3, (1.804, 46.6)),  # 1
        (10.001, 4.91, None),
        (44.432, 0.8, (1.788, 47.4)),
        (7.981, 3.64, None),
        (-432.818, 0.5, (1.755, 52.3)),  # 5
        (14.102, 1.26, None),
        (14.377, 2.36, (1.95906, 17.5)),
        (38.724, d8, None),
        (INF, 1.0, None),  # 9: stop
        (9.716, 2.98, (1.55332, 71.7)),  # 10
        (-33.063, 2.59, None),
        (34.349, 1.53, (1.497, 81.5)),
        (-16.775, 0.4, (1.883, 40.8)),
        (42.341, 0.13, None),
        (11.276, 1.61, (1.497, 81.5)),  # 15
        (-30.055, 0.4, (1.91082, 35.3)),
        (11.924, 0.25, None),
        (12.868, 1.89, (1.6968, 55.5)),
        (-12.785, d19, None),
        (42.92, 0.8, (1.85135, 40.1)),  # 20
        (35.08, d21, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715092B2/embodiment-10")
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

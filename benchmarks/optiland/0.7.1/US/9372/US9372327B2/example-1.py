"""US9372327B2/example-1: zoom lens, 11 elements, 5.13 to 77.6 mm, f/3.58 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d22
    1: (5.13, 3.58, 33.6, 0.7, 22.68, 5.5, 5.84),
    2: (32.66, 5.1, 6.77, 21.5, 3.74, 4.88, 15.82),
    3: (77.6, 6.08, 2.86, 29.28, 1.39, 21.28, 6.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.0277412, -4.95264e-04, -1.36656e-05, 3.07429e-07, -3.98209e-08),
    14: (-10.8538, 1.07778e-04, -2.95978e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (44.484, 1.0, (1.85478, 24.8)),  # 1
        (28.329, 2.9, (1.497, 81.5)),
        (209.407, 0.2, None),
        (30.289, 2.2, (1.6968, 55.5)),
        (124.464, d5, None),  # 5
        (139.397, 0.65, (1.804, 46.6)),
        (6.596, 3.74, None),
        (-17.756, 0.5, (1.6968, 55.5)),
        (53.777, 0.2, None),
        (15.073, 1.25, (1.95906, 17.5)),  # 10
        (45.148, d11, None),
        (INF, 0.46, None),  # 12: stop
        (5.525, 2.2, (1.55332, 71.7)),
        (-24.638, 0.59, None),
        (14.539, 0.7, (1.8061, 33.3)),  # 15
        (4.821, 0.4, None),
        (7.733, 1.4, (1.48749, 70.2)),
        (17.589, 0.9, None),
        (INF, d19, None),
        (18.2, 1.85, (1.7725, 49.6)),  # 20
        (-39.183, 0.5, (1.80518, 25.4)),
        (104.375, d22, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9372327B2/example-1")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

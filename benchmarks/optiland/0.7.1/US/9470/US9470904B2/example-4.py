"""US9470904B2/example-4: zoom lens, 11 elements, 5.13 to 77.6 mm, f/3.58 to 6.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (5.13, 3.58, 37.82, 0.7, 22.68, 6.4, 5.8),
    2: (18.81, 4.72, 11.66, 14.39, 6.6, 4.99, 14.08),
    3: (77.6, 6.07, 2.83, 29.25, 1.39, 22.14, 6.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.0281482, -5.11671e-04, -1.41521e-05, 2.90395e-07, -4.05939e-08),
    14: (-10.8553, 8.96729e-05, -3.50338e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (44.452, 1.0, (1.85478, 24.8)),  # 1
        (28.34, 2.9, (1.497, 81.5)),
        (210.84, 0.2, None),
        (30.299, 2.2, (1.6968, 55.5)),
        (124.282, d5, None),  # 5
        (132.715, 0.65, (1.804, 46.6)),
        (6.602, 3.75, None),
        (-17.644, 0.5, (1.6968, 55.5)),
        (53.704, 0.2, None),
        (15.107, 1.25, (1.95906, 17.5)),  # 10
        (45.209, d11, None),
        (INF, 0.46, None),  # 12: stop
        (5.519, 2.2, (1.55332, 71.7)),
        (-24.286, 0.6, None),
        (14.548, 0.7, (1.8061, 33.3)),  # 15
        (4.81, 0.46, None),
        (7.779, 1.4, (1.48749, 70.2)),
        (17.634, d18, None),
        (18.2, 1.85, (1.7725, 49.6)),
        (-37.698, 0.5, (1.80518, 25.4)),  # 20
        (108.654, d21, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9470904B2/example-4")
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

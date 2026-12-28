"""US8891180B2/example-1: zoom lens, 11 elements, 5.14 to 51.92 mm, f/3.62 to 5.34. Optiland 0.7.1.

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
    1: (5.14, 3.62, 33.57, 0.7, 22.85, 5.55, 5.83),
    2: (26.87, 5.15, 8.21, 18.67, 4.65, 3.76, 16.17),
    3: (91.96, 6.45, 2.41, 30.05, 0.1, 23.13, 6.34),
    4: (10.57, 4.33, 20.14, 6.87, 11.51, 5.33, 10.39),
    5: (51.92, 5.34, 4.27, 26.95, 2.47, 11.02, 12.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.00573745, -4.78728e-04, -1.47023e-05, 2.45877e-07, -3.61188e-08),
    14: (-9.934, 1.11861e-04, -5.24268e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (43.355, 0.7, (1.85478, 24.8)),  # 1
        (27.876, 2.8, (1.497, 81.5)),
        (186.575, 0.2, None),
        (30.333, 2.2, (1.6968, 55.5)),
        (124.611, d5, None),  # 5
        (131.6, 0.65, (1.804, 46.6)),
        (6.543, 3.75, None),
        (-17.777, 0.5, (1.6968, 55.5)),
        (55.432, 0.2, None),
        (15.111, 1.25, (1.95906, 17.5)),  # 10
        (45.565, d11, None),
        (20.0, 0.1, None),  # 12: stop
        (5.625, 2.2, (1.55332, 71.7)),
        (-25.277, 0.62, None),
        (14.271, 0.7, (1.8061, 33.3)),  # 15
        (4.838, 0.38, None),
        (7.477, 1.4, (1.48749, 70.2)),
        (17.169, 0.9, None),
        (INF, d19, None),
        (18.33, 1.85, (1.7725, 49.6)),  # 20
        (-38.5, 0.5, (1.80518, 25.4)),
        (107.333, d22, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8891180B2/example-1")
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

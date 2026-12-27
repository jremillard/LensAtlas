"""US11314065B2/example-1: zoom lens, 13 elements, 6.69 to 130.75 mm, f/2.06 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d19, d25
    1: (6.69, 2.06, 36.1, 0.97, 40.4, 14.69, 2.34, 14.52),
    2: (43.97, 3.6, None, 30.22, 11.15, 1.34, 6.26, 23.94),
    3: (130.75, 4.12, None, 39.96, 1.41, 1.34, 20.07, 10.13),
}

ASPHERES = {  # surface: K, A4
    14: (-0.346301, -1.45222e-05),
    15: (0.0, 2.23251e-05),
}  # fmt: skip


def rows(d5, d12, d13, d19, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (55.076, 1.43, (1.90366, 31.3)),  # 1
        (37.549, 6.55, (1.497, 81.5)),
        (-427.274, 0.17, None),
        (37.663, 3.51, (1.497, 81.5)),
        (139.59, d5, None),  # 5
        (217.94, 0.9, (1.90366, 31.3)),
        (11.63, 5.91, None),
        (-32.878, 2.92, (1.963, 24.1)),
        (-14.758, 0.74, (1.804, 46.5)),
        (31.381, 0.17, None),  # 10
        (23.136, 2.59, (1.963, 24.1)),
        (149.908, d12, None),
        (INF, d13, None),  # 13: stop
        (11.99, 5.13, (1.58313, 59.4)),
        (-96.919, 4.22, None),  # 15
        (55.161, 0.84, (1.9165, 31.6)),
        (10.258, 4.57, None),
        (18.012, 2.35, (1.497, 81.5)),
        (-44.048, d19, None),
        (28.314, 1.98, (1.60342, 38)),  # 20
        (-53.097, 0.73, None),
        (-18.201, 0.6, (1.59551, 39.2)),
        (15.391, 0.64, None),
        (17.012, 4.31, (1.48749, 70.2)),
        (-15.207, d25, None),  # 25
        (INF, 0.92, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11314065B2/example-1")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

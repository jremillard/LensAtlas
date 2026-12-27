"""US9081170B2/example-1: zoom lens, 13 elements, 3.8 to 38 mm, f/1.8 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d21, d24
    1: (3.8, 1.8, 38.29, 0.75, 23.58, 10.21, 1.01, 3.57, 4.94),
    2: (9.64, 2.69, None, 10.79, 13.54, 6.82, 4.39, 6.19, 2.32),
    3: (38.0, 3.0, None, 21.83, 2.5, 2.3, 8.92, 4.88, 3.63),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.215687, 2.09137e-05, 1.80348e-06, 4.17042e-09),
    13: (-0.428454, -2.70765e-05, 1.26975e-06, -3.53158e-09),
    14: (10.0711, 2.66707e-04, 1.24774e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (65.289, 1.35, (1.84666, 23.9)),  # 1
        (29.899, 4.25, (1.60311, 60.6)),
        (2700.072, 0.18, None),
        (27.376, 2.59, (1.7725, 49.6)),
        (88.653, d5, None),  # 5
        (-8490.837, 0.8, (1.85135, 40.1)),
        (7.098, 3.38, None),
        (-16.926, 0.55, (1.6968, 55.5)),
        (30.226, 0.43, None),
        (18.25, 1.65, (1.94595, 18)),  # 10
        (503.407, d11, None),
        (INF, d12, None),  # 12: stop
        (9.793, 4.32, (1.58313, 59.4)),
        (-26.668, 1.35, None),
        (83.519, 0.55, (1.76182, 26.5)),  # 15
        (8.613, 0.51, None),
        (10.71, 3.14, (1.59282, 68.6)),
        (-17.404, d18, None),
        (-24.9, 1.39, (1.92286, 18.9)),
        (-10.987, 0.65, (1.6968, 55.5)),  # 20
        (13.484, d21, None),
        (12.181, 0.5, (1.92286, 18.9)),
        (6.704, 3.1, (1.7725, 49.6)),
        (-48.434, d24, None),
        (INF, 2.38, (1.51633, 64.1)),  # 25
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9081170B2/example-1")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

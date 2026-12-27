"""US8023199B2/example-1: zoom lens, 7 elements, 3.74 to 21.56 mm, f/2.88 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (3.74, 2.88, 52.515, 21.65, 2.06, 3.68),
    2: (9.8, 4.66, None, 6.69, 10.21, 3.19),
    3: (21.56, 6.0, None, 1.5, 24.3, 2.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.99446e-05, -9.63628e-07, 2.04237e-10, 0.0),
    2: (-3.135, 6.09572e-05, 8.29447e-06, -1.60404e-07, 7.16869e-10),
    3: (0.0, -6.39964e-04, 8.67632e-06, -6.0302e-08, 0.0),
    4: (0.0, -4.71619e-04, 5.19991e-06, -4.06136e-08, 0.0),
    6: (0.084, -6.35142e-04, 6.90448e-05, -1.20381e-05, 7.546e-07),
    7: (0.0, 1.97786e-04, 7.07487e-05, -1.13387e-05, 8.32015e-07),
    14: (0.0, 1.15151e-03, -1.30691e-05, 2.68138e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-33.0, 0.7, (1.883, 40.76)),  # 1
        (7.781, 2.5, None),
        (27.495, 1.9, (2.1022, 16.8)),
        (-416.858, d4, None),
        (INF, 0.3, None),  # 5: stop
        (5.479, 1.8, (1.61881, 63.85)),
        (-28.056, 0.3, None),
        (7.138, 1.75, (1.57099, 50.8)),
        (-23.817, 0.6, (1.90366, 31.32)),
        (4.123, 0.8, None),  # 10
        (9.992, 1.1, (1.531, 55.6)),
        (54.381, d12, None),
        (-15.353, 1.3, (1.883, 40.76)),
        (-7.372, d14, None),
        (INF, 0.4, (1.51633, 64.14)),  # 15
        (INF, 0.4, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023199B2/example-1")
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

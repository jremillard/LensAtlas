"""US8023199B2/example-6: zoom lens, 7 elements, 4.49 to 21.56 mm, f/3.5 to 6. Optiland 0.7.1.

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
    1: (4.49, 3.5, 45.23, 14.92, 1.23, 3.37),
    2: (9.8, 5.44, None, 6.16, 8.08, 2.55),
    3: (21.56, 6.0, None, 1.5, 20.52, 2.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.67543e-04, -3.19659e-06, 5.23731e-09, 0.0),
    2: (-3.135, 1.59061e-03, -1.99516e-05, 8.78972e-07, -1.5776e-08),
    6: (-0.009, -3.60051e-04, 2.49613e-05, -6.08935e-06, 7.546e-07),
    7: (0.0, 1.8612e-04, 2.61785e-05, -4.67752e-06, 1.01515e-06),
    11: (0.0, -1.32642e-03, -1.4523e-04, 0.0, 0.0),
    12: (0.0, 6.47255e-04, 6.74404e-06, 0.0, 0.0),
    14: (0.0, 2.0493e-04, -1.01224e-05, 1.83143e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-51.865, 0.7, (1.85135, 40.1)),  # 1
        (6.577, 1.8, None),
        (9.48, 2.0, (2.0017, 20.6)),
        (18.105, d4, None),
        (INF, 0.3, None),  # 5: stop
        (5.349, 2.0, (1.76802, 49.24)),
        (-42.129, 0.1, None),
        (10.657, 1.75, (1.7725, 49.6)),
        (-5.835, 0.6, (1.90366, 31.32)),
        (4.269, 0.6, None),  # 10
        (6.623, 1.1, (1.497, 81.54)),
        (9.614, d12, None),
        (73.671, 1.4, (1.85135, 40.1)),
        (-15.796, d14, None),
        (INF, 0.4, (1.51633, 64.14)),  # 15
        (INF, 0.4, None),
        (INF, 0.4, (1.517, 64.2)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023199B2/example-6")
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

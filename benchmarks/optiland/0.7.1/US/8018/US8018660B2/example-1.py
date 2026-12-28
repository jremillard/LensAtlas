"""US8018660B2/example-1: zoom lens, 11 elements, 4.22 to 62.17 mm, f/1.85 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.22, 1.85, 28.06, 0.65, 19.88, 6.2, 6.15),
    2: (27.15, 2.96, 4.74, 16.3, 4.23, 2.36, 9.99),
    3: (62.17, 3.2, 2.07, 19.73, 0.8, 8.3, 4.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.216457, -2.58526e-05, -1.06474e-06, 3.81986e-08, -8.07093e-10),
    13: (0.0, 1.85304e-04, -5.42864e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (38.308, 1.15, (1.84666, 23.9)),  # 1
        (20.841, 4.3, (1.60311, 60.6)),
        (INF, 0.2, None),
        (19.937, 2.6, (1.6968, 55.5)),
        (55.328, d5, None),  # 5
        (36.632, 0.6, (1.883, 40.8)),
        (4.951, 2.24, None),
        (-22.767, 0.6, (1.7725, 49.6)),
        (12.886, 0.54, None),
        (9.947, 1.4, (1.92286, 18.9)),  # 10
        (42.747, d11, None),
        (10.73, 2.55, (1.58313, 59.4)),
        (-37.223, 1.4, None),
        (INF, 2.3, None),  # 14: stop
        (76.986, 0.6, (1.76182, 26.5)),  # 15
        (9.6, 0.22, None),
        (12.605, 2.0, (1.48749, 70.2)),
        (-23.245, d18, None),
        (15.256, 1.8, (1.7725, 49.6)),
        (-19.828, 0.55, (1.92286, 18.9)),  # 20
        (-50.464, d21, None),
        (INF, 1.5, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018660B2/example-1")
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

"""US8325425B2/table-14: zoom lens, 8 elements, 6.134 to 40.121 mm, f/3.36 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.1338, 3.35969, 35.0631, 0.5, 17.0651, 3.8959, 5.6117, 0.494692),
    2: (15.6371, 3.84965, None, 11.4355, 5.3765, 4.3424, 7.8582, 0.537753),
    3: (40.1213, 5.84335, None, 18.9917, 1.45, 17.9582, 2.6709, 0.504292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 8.0093e-05, -8.24171e-07, 7.0248e-09, 0.0),
    5: (-2.80748, 1.5117e-03, -1.93182e-05, 3.79463e-07, -1.27953e-09),
    9: (-0.381122, 1.92672e-05, 2.36355e-05, -5.76293e-06, 5.76364e-07),
    14: (0.0, 5.48957e-05, 4.0048e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (25.31776, 0.8, (1.92286, 20.9)),  # 1
        (18.23858, 2.9, (1.7725, 49.6)),
        (141.436, d3, None),
        (-74.12426, 0.95, (1.85976, 40.6)),
        (5.92627, 1.4714, None),  # 5
        (8.2892, 1.7, (2.14422, 17.5)),
        (12.83109, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.63999, 2.45, (1.80139, 45.4)),
        (11.40598, 0.5, (1.92286, 20.9)),  # 10
        (4.08736, 0.48, None),
        (11.58038, 1.5, (1.8042, 46.5)),
        (-46.42335, d13, None),
        (16.70893, 1.7, (1.8061, 40.7)),
        (-271.1035, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325425B2/table-14")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US12085700B2/example-3: zoom lens, 13 elements, 16.564 to 33.914 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d17, d20, d23
    1: (16.5645, 4.12335, 53.582, 22.0155, 1.9469, 4.5464, 16.42419),
    2: (22.3687, 4.11303, None, 11.3658, 1.193, 4.2921, 24.950439),
    3: (33.9142, 4.12447, None, 1.0, 0.5, 8.5836, 37.78573),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.422185, -1.87704e-05, 3.97883e-08, -1.3686e-09, 7.00329e-12, -2.05342e-14),
    11: (0.0, 1.06752e-05, -4.948e-08, 5.02457e-10, -3.90915e-12, -4.06204e-24),
    16: (0.0, -2.00079e-05, -4.55351e-08, 4.52795e-10, -1.80063e-12, 0.0),
    17: (0.0, 6.17489e-06, -9.32563e-08, 3.00285e-10, -1.52687e-12, 0.0),
}  # fmt: skip


def rows(d8, d17, d20, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (43.5538, 2.5, (1.77497, 49.6)),  # 1
        (19.9537, 4.8698, None),
        (31.2577, 2.6, (1.59387, 61.1)),
        (12.4409, 12.9923, None),
        (-29.4975, 1.5146, (1.497, 81.6)),  # 5
        (-410.1264, 0.9538, None),
        (65.0173, 3.6639, (1.87952, 29.4)),
        (-144.9407, d8, None),
        (19.2258, 0.85, (1.95375, 32.3)),
        (12.5019, 6.8837, (1.70523, 41)),  # 10
        (-548.2289, 3.5743, None),
        (INF, 2.0, None),  # 12: stop
        (50.5743, 0.8, (1.90366, 31.3)),
        (11.0395, 4.4021, (1.59283, 68.6)),
        (82.3248, 7.6627, None),  # 15
        (35.8993, 5.2738, (1.5225, 62.2)),
        (-21.2461, d17, None),
        (79.8354, 3.9661, (1.92286, 20.9)),
        (-37.985, 0.8, (1.90366, 31.3)),
        (22.2092, d20, None),  # 20
        (28.3584, 6.4519, (1.51742, 52.1)),
        (-66.0583, 1.2, (2.001, 29.1)),
        (148.0976, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12085700B2/example-3")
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

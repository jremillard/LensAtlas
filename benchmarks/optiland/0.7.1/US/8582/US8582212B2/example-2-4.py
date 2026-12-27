"""US8582212B2/example-2-4: zoom lens, 8 elements, 14.28 to 41.16 mm, f/3.64 to 5.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (14.28, 3.64, 40.82, 26.874, 1.7, 8.587),
    2: (24.241, 4.5, None, 12.04, 4.817, 16.249),
    3: (41.16, 5.8, None, 3.1, 9.576, 28.185),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (71.0698, 2.8898e-06, -2.8831e-07, 3.5469e-09, -2.3921e-11),
    4: (1.868, -4.2096e-05, -5.0518e-07, 2.7008e-09, -2.7653e-11),
    8: (0.0, -3.241e-05, 1.8766e-08, 1.6634e-09, -1.0526e-10),
    9: (0.0, 5.4652e-05, 1.5262e-07, -3.7265e-09, -6.1662e-11),
    13: (-53.753, 2.1154e-05, -4.6684e-06, 1.5965e-07, -1.5934e-09),
    14: (-0.9154, -1.8555e-04, -2.237e-07, 9.0088e-08, -1.1775e-09),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (65.978, 1.8, (1.788, 47.37)),  # 1
        (12.45, 3.981, None),
        (90.0, 2.0, (1.52542, 55.78)),
        (20.18, 3.524, None),
        (22.924, 2.607, (1.84666, 23.78)),  # 5
        (49.658, d6, None),
        (INF, 1.0, None),  # 7: stop
        (13.846, 4.339, (1.58313, 59.46)),
        (-30.911, 3.937, None),
        (-49.029, 1.0, (1.8044, 39.59)),  # 10
        (9.821, 4.813, (1.497, 81.54)),
        (-14.605, d12, None),
        (31.473, 1.991, (1.52542, 55.78)),
        (14.165, d14, None),
        (-74.64, 2.8, (1.801, 34.97)),  # 15
        (-37.283, 12.993, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8582212B2/example-2-4")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

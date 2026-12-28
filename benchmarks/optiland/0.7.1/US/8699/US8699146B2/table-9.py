"""US8699146B2/table-9: zoom lens, 8 elements, 5.1 to 49.26 mm, f/3.2 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d15, d17, d21
    1: (5.1, 3.2, 39.1, 0.48, 13.265, 3.0, 5.569, 0.587984),
    2: (16.0, 4.5, 13.6, 11.393, 4.509, 5.907, 8.943, 0.585239),
    3: (49.26, 5.8, 4.5, 22.413, 0.4, 15.264, 5.606, 0.582597),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 9.047e-06, -6.462e-06, 2.509e-07, -8.033e-08),
    10: (0.0, -5.619e-04, 1.796e-05, -2.75e-06, 0.0),
    12: (-1.0, -2.299e-04, 9.657e-05, -4.151e-05, 0.0),
    13: (0.0, 3.297e-04, -5.819e-04, 2.994e-05, 0.0),
    14: (0.0, 1.96e-03, -7.421e-04, 7.999e-05, 0.0),
    15: (0.0, 4.157e-03, -1.705e-04, 6.062e-05, 0.0),
    16: (0.0, -2.828e-04, -1.38e-04, 6.287e-06, -9.165e-08),
    17: (0.0, -2.82e-04, -1.251e-04, 4.788e-06, -4.662e-08),
}  # fmt: skip


def rows(d4, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (21.548, 0.9, (1.84666, 23.8)),  # 1
        (16.132, 0.342, None),
        (17.45, 3.05, (1.618, 63.4)),
        (-307.365, d4, None),
        (-1000.0, 0.6, (1.83481, 42.7)),  # 5
        (4.98, 1.84, None),
        (23.421, 0.5, (1.618, 63.4)),
        (6.694, 0.05, None),
        (6.463, 1.9, (1.6355, 23.6)),
        (46.264, d10, None),  # 10
        (INF, 0.6, None),  # 11: stop
        (4.342, 2.039, (1.497, 81.6)),
        (-11.489, 0.1, None),
        (39.322, 1.996, (1.60641, 27.2)),
        (6.053, d15, None),  # 15
        (40.757, 1.45, (1.54358, 55.7)),
        (-43.271, d17, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8699146B2/table-9")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US8432618B2/embodiment-3: zoom lens, 11 elements, 4.748 to 91.688 mm, f/2.9 to 4.64. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7485, 2.89958, 38.8253, 0.6, 28.7871, 4.9487, 7.2273, 0.910273),
    2: (30.0011, 3.70329, None, 21.3268, 4.7044, 6.293, 14.9939, 0.889049),
    3: (91.6883, 4.63694, None, 29.9805, 2.1, 21.9349, 4.5485, 0.888759),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.01434e-05, -2.07152e-07, -8.16499e-09, 5.0093e-11),
    7: (0.0, 7.45194e-05, -2.14902e-06, 2.34958e-07, -4.86509e-09),
    15: (0.0, -4.76896e-04, -8.13015e-06, -6.88452e-07, 1.23317e-08),
    18: (0.0, -2.06222e-05, 1.34005e-06, -2.15312e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (55.06365, 1.15, (1.84666, 23.8)),  # 1
        (33.77211, 5.331, (1.497, 81.6)),
        (-359.8534, 0.15, None),
        (29.08304, 3.4, (1.72916, 54.7)),
        (70.91069, d5, None),  # 5
        (161.3924, 1.4, (1.85135, 40.1)),
        (7.61723, 3.8344, None),
        (-33.7615, 0.8, (1.7725, 49.6)),
        (13.4549, 0.7486, None),
        (13.93989, 2.1, (1.92286, 20.9)),  # 10
        (218.532, d11, None),
        (INF, 1.2, None),  # 12: stop
        (6.74429, 2.0, (1.497, 81.6)),
        (78.71621, 2.6, None),
        (13.2566, 1.7, (1.74993, 45.4)),  # 15
        (-11.91012, 0.45, (1.8061, 33.3)),
        (9.13979, d17, None),
        (16.3954, 2.9, (1.60602, 57.4)),
        (-12.741, 0.55, (1.68893, 31.2)),
        (-39.24927, d20, None),  # 20
        (INF, 0.9, (1.51633, 64)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8432618B2/embodiment-3")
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

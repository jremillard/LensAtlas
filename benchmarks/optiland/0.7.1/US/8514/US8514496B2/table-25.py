"""US8514496B2/table-25: zoom lens, 14 elements, 18.6 to 134.9 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d21, d26
    1: (18.6, 3.6, 38.35, 2.352, 18.957, 6.732, 37.863507),
    2: (69.88, 5.27, 11.17, 32.8, 6.6, 2.542, 62.710412),
    3: (134.9, 5.8, 5.87, 44.886, 1.94, 2.0, 72.35342),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.07e-05, -9.139e-08, 2.722e-10, -2.337e-13),
    26: (0.0, 6.65e-05, 2.357e-07, 9.755e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (140.454, 1.8, (1.84666, 23.8)),  # 1
        (62.395, 7.624, (1.5168, 64.2)),
        (-437.153, 0.15, None),
        (51.428, 4.924, (1.7725, 49.6)),
        (152.593, d5, None),  # 5
        (446.39, 0.2, (1.52972, 42.7)),
        (128.3, 1.25, (1.83481, 42.7)),
        (12.714, 5.616, None),
        (-37.804, 1.416, (1.83481, 42.7)),
        (49.0, 0.601, None),  # 10
        (30.357, 3.685, (1.84666, 23.8)),
        (-28.149, 0.684, None),
        (-19.151, 1.25, (1.7725, 49.6)),
        (-131.493, d14, None),
        (INF, 0.7, None),  # 15: stop
        (47.691, 2.284, (1.48749, 70.4)),
        (-75.61, 0.5, None),
        (24.055, 3.33, (1.48749, 70.4)),
        (-161.464, 1.284, None),
        (-39.241, 1.3, (1.70154, 41.2)),  # 20
        (251.043, d21, None),
        (18.272, 4.863, (1.497, 81.6)),
        (-36.84, 1.633, None),
        (-85.19, 1.458, (1.8044, 39.6)),
        (17.028, 4.41, (1.58913, 61.2)),  # 25
        (-176.992, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514496B2/table-25")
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

"""US8064144B2/table-4: zoom lens, 12 elements, 4.713 to 97.716 mm, f/2.9 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7135, 2.90061, 39.0553, 0.6545, 28.3328, 5.977, 5.8414, 0.370016),
    2: (32.2077, 3.42257, None, 25.5533, 3.0495, 6.9976, 12.05, 0.370014),
    3: (97.7165, 5.05142, None, 32.6164, 1.3091, 25.9569, 1.8838, 0.369139),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-6.51516, 1.8547e-04, -2.94467e-06, 3.17185e-08, 9.46754e-10, -4.06466e-11),
    9: (19.6222, 1.45329e-04, -5.97511e-06, 1.32603e-07, -3.11453e-09, -4.13309e-12),
    16: (0.0, -3.49509e-04, -1.57238e-06, -9.09262e-07, 4.55753e-08, 0.0),
    19: (0.0, -1.00133e-05, 1.18861e-06, -1.20988e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (45.52425, 1.3, (1.84666, 23.8)),  # 1
        (32.16757, 6.0, (1.497, 81.6)),
        (-474.3644, 0.15, None),
        (31.42311, 3.2, (1.60311, 60.7)),
        (71.93247, d5, None),  # 5
        (85.97154, 0.7, (1.90366, 31.3)),
        (7.7875, 4.7, None),
        (-20.49027, 0.8, (1.66547, 55.2)),
        (31.55131, 0.85, None),
        (20.4961, 2.45, (1.92286, 20.9)),  # 10
        (-33.70458, 0.6, (1.83481, 42.7)),
        (150.0776, d12, None),
        (INF, 2.3, None),  # 13: stop
        (8.35327, 1.9, (1.6968, 55.5)),
        (53.32427, 2.25, None),  # 15
        (9.98413, 1.58, (1.66547, 55.2)),
        (-21.94441, 0.5, (1.71736, 29.5)),
        (6.46504, d18, None),
        (13.63884, 3.8, (1.60602, 57.4)),
        (-10.92392, 0.6, (1.68893, 31.2)),  # 20
        (-48.40053, d21, None),
        (INF, 1.5, (1.51633, 64)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8064144B2/table-4")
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

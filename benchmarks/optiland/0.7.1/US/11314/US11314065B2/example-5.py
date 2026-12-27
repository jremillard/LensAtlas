"""US11314065B2/example-5: zoom lens, 13 elements, 6.09 to 119.98 mm, f/2.06 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d19, d25
    1: (6.09, 2.06, 36.6, 1.24, 32.66, 10.87, 1.52, 12.6),
    2: (40.53, 3.6, None, 33.78, 2.13, 4.44, 3.34, 25.21),
    3: (119.98, 4.12, None, 50.0, 1.6, 1.4, 16.08, 8.53),
}

ASPHERES = {  # surface: K, A4
    14: (-0.438342, -1.90277e-05),
    15: (0.0, 1.61436e-05),
}  # fmt: skip


def rows(d5, d12, d13, d19, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (67.766, 1.18, (1.90366, 31.3)),  # 1
        (44.141, 4.36, (1.497, 81.5)),
        (-281.156, 0.17, None),
        (38.91, 2.93, (1.497, 81.5)),
        (114.261, d5, None),  # 5
        (-1090.414, 0.69, (1.90366, 31.3)),
        (10.714, 4.46, None),
        (-28.296, 2.05, (1.963, 24.1)),
        (-14.209, 0.6, (1.804, 46.5)),
        (30.405, 0.17, None),  # 10
        (21.655, 2.43, (1.963, 24.1)),
        (-2310.216, d12, None),
        (INF, d13, None),  # 13: stop
        (9.876, 3.84, (1.58313, 59.4)),
        (-215.273, 2.9, None),  # 15
        (32.417, 0.6, (1.9165, 31.6)),
        (8.96, 3.19, None),
        (16.739, 2.17, (1.497, 81.5)),
        (-43.497, d19, None),
        (25.111, 1.73, (1.60342, 38)),  # 20
        (-74.016, 1.0, None),
        (-18.806, 0.6, (1.59551, 39.2)),
        (14.015, 0.17, None),
        (14.143, 4.01, (1.48749, 70.2)),
        (-15.505, d25, None),  # 25
        (INF, 0.92, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11314065B2/example-5")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

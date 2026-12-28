"""US7715112B2/example-7: zoom lens, 13 elements, 1 to 19.87 mm, f/2.85 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d24, d26
    1: (1.0, 2.85, 36.3, 0.15, 8.24, 1.56, 1.07, 0.638989),
    2: (7.77, 3.75, None, 6.66, 1.15, 2.24, 2.64, 0.64777),
    3: (19.87, 5.86, None, 7.88, 0.35, 7.7, 0.3, 0.679641),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0237811, -8.54193e-03, -1.72413e-03, 2.00566e-04, -3.48028e-04),
}  # fmt: skip


def rows(d5, d13, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (13.616, 0.38, (1.8061, 33.3)),  # 1
        (7.075, 1.21, (1.496999, 81.5)),
        (173.509, 0.02, None),
        (6.966, 0.8, (1.603112, 60.6)),
        (27.466, d5, None),  # 5
        (10.765, 0.21, (1.882997, 40.8)),
        (2.023, 0.78, None),
        (12.065, 0.16, (1.882997, 40.8)),
        (3.084, 0.75, None),
        (-6.569, 0.14, (1.834, 37.2)),  # 10
        (185.126, 0.02, None),
        (5.423, 0.48, (1.92286, 18.9)),
        (-24.794, d13, None),
        (INF, 0.27, None),  # 14: stop
        (1.994, 0.63, (1.6935, 53.2)),  # 15
        (11.713, 0.35, None),
        (3.422, 0.2, (1.8061, 33.3)),
        (1.867, 0.09, None),
        (3.666, 0.12, (2.0033, 28.3)),
        (1.344, 0.45, (1.743997, 44.8)),  # 20
        (-57.563, d21, None),
        (4.406, 0.53, (1.743198, 49.3)),
        (-4.213, 0.1, (1.688931, 31.1)),
        (14.312, d24, None),
        (INF, 0.14, (1.51633, 64.1)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7715112B2/example-7")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

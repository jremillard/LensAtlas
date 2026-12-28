"""US9946054B2/example-7: zoom lens, 14 elements, 3.69 to 250 mm, f/3.5 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d22, d25
    1: (3.69, 3.5, 40.73, 0.76, 32.26, 18.16, 3.79, 3.61, 10.39),
    2: (30.39, 4.5, 7.27, 47.5, 1.95, 9.65, 9.61, 10.39, 19.45),
    3: (250.0, 5.88, 0.89, 75.59, 2.3, 0.45, 13.31, 23.56, 7.69),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.75754e-05, 2.72897e-07, -1.65454e-09),
    13: (0.460947, -9.93967e-05, -1.75955e-06, -1.07588e-08),
    14: (0.0, 7.67867e-05, -1.79385e-06, 4.70185e-09),
}  # fmt: skip


def rows(d5, d11, d12, d19, d22, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (81.397, 1.45, (1.91082, 35.3)),  # 1
        (51.66, 5.65, (1.497, 81.5)),
        (-1354.043, 0.05, None),
        (50.644, 4.36, (1.43875, 94.9)),
        (240.463, d5, None),  # 5
        (214.814, 0.75, (1.83481, 42.7)),
        (8.494, 5.44, None),
        (-20.911, 0.5, (1.88202, 37.2)),
        (37.005, 0.16, None),
        (24.128, 2.25, (1.95906, 17.5)),  # 10
        (-101.151, d11, None),
        (INF, d12, None),  # 12: stop
        (10.776, 2.56, (1.59201, 67)),
        (92.245, 1.38, None),
        (19.755, 0.5, (1.83481, 42.7)),  # 15
        (11.692, 0.23, None),
        (15.143, 0.5, (1.883, 40.8)),
        (9.198, 2.92, (1.497, 81.5)),
        (-16.681, d19, None),
        (-316.197, 0.5, (1.83481, 42.7)),  # 20
        (10.864, 1.34, (1.5927, 35.3)),
        (26.493, d22, None),
        (22.151, 2.98, (1.6968, 55.5)),
        (-16.075, 0.5, (2.00069, 25.5)),
        (-29.742, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9946054B2/example-7")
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

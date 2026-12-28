"""US8514497B2/example-1: zoom lens, 7 elements, 4.43 to 20.85 mm, f/2.88 to 6.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14, d16
    1: (4.43, 2.88, 41.17, 13.23, 3.32, 2.63, 0.988661),
    2: (12.57, 4.53, 17.13, 2.75, 12.88, 2.49, 0.967505),
    3: (20.85, 6.18, 10.53, 0.48, 22.44, 2.35, 0.943375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.35727e-06, 1.47334e-06, -1.42102e-08, 0.0),
    2: (-2.429, 1.32442e-03, -1.7304e-05, 4.97598e-07, -5.2631e-09),
    5: (-0.255852, -3.19809e-04, -7.69713e-06, 5.94453e-07, -5.01903e-08),
    13: (-831.012, 4.71327e-04, -3.30079e-05, 1.21214e-06, -1.84005e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-481.789, 1.05, (1.91082, 35.3)),  # 1
        (5.55, 1.82, None),
        (9.397, 1.52, (2.10225, 16.8)),
        (16.651, d4, None),
        (5.797, 1.56, (1.84954, 40.1)),  # 5
        (117.422, 0.2, None),
        (7.626, 1.1, (1.6968, 55.5)),
        (-27.267, 0.4, (1.80518, 25.4)),
        (3.934, 0.86, None),
        (974.786, 0.9, (1.6968, 55.5)),  # 10
        (-13.197, 0.5, None),
        (INF, d12, None),  # 12: stop
        (51.173, 1.7, (1.6935, 53.2)),
        (-20.163, d14, None),
        (INF, 0.8, (1.51633, 64.1)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514497B2/example-1")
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

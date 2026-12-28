"""US8514497B2/example-2: zoom lens, 7 elements, 4.43 to 21.02 mm, f/2.88 to 6.18. Optiland 0.7.1.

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
    1: (4.43, 2.88, 41.15, 13.09, 3.15, 2.49, 1.003718),
    2: (9.1, 4.53, 23.07, 4.83, 8.53, 2.49, 1.017514),
    3: (21.02, 6.18, 10.44, 0.4, 22.27, 2.39, 1.093702),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.64766, 1.12719e-03, -2.2316e-05, 5.79278e-07, -8.21851e-09),
    5: (0.209358, -3.46638e-04, -6.2685e-06, 2.56315e-07, -1.19124e-08),
    13: (-2050.86, 4.20507e-04, -3.30081e-05, 1.21213e-06, -1.79862e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-321.478, 1.05, (2.082, 30.4)),  # 1
        (5.979, 1.57, None),
        (10.908, 1.65, (2.18013, 15.5)),
        (28.499, d4, None),
        (7.38, 1.47, (1.84954, 40.1)),  # 5
        (-155.074, 0.2, None),
        (5.759, 1.58, (1.6968, 55.5)),
        (-18.858, 0.4, (1.80518, 25.4)),
        (3.81, 0.91, None),
        (-22.397, 0.87, (1.6968, 55.5)),  # 10
        (-9.861, 0.5, None),
        (INF, d12, None),  # 12: stop
        (57.572, 1.43, (1.6935, 53.2)),
        (-17.59, d14, None),
        (INF, 0.8, (1.51633, 64.1)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514497B2/example-2")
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

"""US8149514B2/table-63: zoom lens, 7 elements, 4.267 to 20.485 mm, f/2.91 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.2673, 2.91435, 43.2524, 11.44, 1.5124, 3.9732, 1.024466),
    2: (10.4197, 4.9643, None, 2.3581, 7.8769, 5.2922, 1.017351),
    3: (20.4845, 6.19959, None, 0.15, 23.1427, 1.6441, 1.004957),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.31285e-04, -5.35621e-06, 3.55229e-08, 0.0),
    2: (-1.43656, 1.64031e-03, 1.16442e-05, 3.54201e-08, -9.6742e-10),
    5: (-0.428742, -6.17926e-05, 4.71413e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (48.473, 1.35, (1.883, 40.8)),  # 1
        (4.633, 1.852, None),
        (6.923, 1.6, (1.92287, 18.9)),
        (10.698, d4, None),
        (4.229, 2.0, (1.7725, 49.6)),  # 5
        (9.579, 0.5, (1.64769, 33.8)),
        (3.671, 0.48, None),
        (8.295, 0.5, (1.76183, 26.5)),
        (4.004, 2.0, (1.60311, 60.6)),
        (-11.402, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (37.29, 1.6, (1.60311, 60.6)),
        (-27.365, d13, None),
        (INF, 1.4, (1.51633, 64.1)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8149514B2/table-63")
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

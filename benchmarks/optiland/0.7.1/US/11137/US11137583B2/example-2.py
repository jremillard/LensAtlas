"""US11137583B2/example-2: zoom lens, 7 elements, 18.6 to 53.35 mm, f/3.63 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16
    1: (18.6, 3.63, 36.29, 46.41, 38.39),
    2: (34.0, 5.88, 21.89, 15.78, 55.11),
    3: (53.35, 5.88, 14.36, 2.36, 76.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -6.25403e-05, 3.71513e-07, -3.02162e-09, 1.14069e-11, -1.76153e-14),
    4: (-0.412921, -8.34139e-05, 4.54675e-07, -4.77398e-09, 2.1033e-11, -3.88298e-14),
    12: (0.0, -1.21499e-04, -7.49459e-07, -1.74915e-08, 6.85768e-10, -4.95317e-12),
    13: (0.0, -3.14317e-05, -7.50425e-07, -1.05703e-08, 5.5178e-10, -4.20985e-12),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-382.346, 1.3, (1.60311, 60.6)),  # 1
        (21.029, 1.5, None),
        (18.152, 2.0, (1.5311, 55.9)),
        (13.043, 11.6, None),
        (29.859, 3.4, (1.84666, 23.8)),  # 5
        (42.351, d6, None),
        (INF, 0.26, None),  # 7: stop
        (14.772, 7.0, (1.48749, 70.2)),
        (-65.066, 4.07, None),
        (-22.712, 0.55, (1.7859, 44.2)),  # 10
        (22.72, 0.34, None),
        (21.253, 1.56, (1.5311, 55.9)),
        (17.93, 0.14, None),
        (19.143, 6.07, (1.497, 81.5)),
        (-15.847, 5.71, None),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11137583B2/example-2")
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

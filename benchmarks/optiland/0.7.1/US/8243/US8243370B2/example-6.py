"""US8243370B2/example-6: zoom lens, 7 elements, 6.18 to 21.84 mm, f/2.06 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (6.18, 2.06, 33.39, 16.8, 5.09, 3.48),
    2: (14.0, 3.62, 18.29, 5.02, 14.66, 3.46),
    3: (21.84, 5.05, 11.96, 1.68, 24.23, 3.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.41638e-04, 2.43499e-06, -1.08799e-08, -8.08848e-11),
    2: (-2.37809, 5.52232e-04, -9.41771e-06, 2.91509e-07, -3.62121e-09),
    7: (-0.268719, -9.9685e-05, -2.28406e-07, -1.65409e-08, -4.67934e-10),
    8: (3553.01, 6.20168e-05, -1.41413e-07, 3.03537e-08, -5.26369e-09),
    13: (-2.9722, -3.95134e-04, -5.34539e-06, -8.27917e-07, 0.0),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-22050.281, 1.4, (1.84954, 40.1)),  # 1
        (6.673, 2.7, None),
        (12.573, 1.9, (1.94595, 18)),
        (24.746, d4, None),
        (INF, 0.0, None),  # 5: stop
        (INF, 0.4, None),
        (7.629, 3.0, (1.76753, 49.3)),
        (274.291, 0.33, None),
        (8.757, 1.55, (1.83481, 42.7)),
        (62.61, 0.85, (2.00069, 25.5)),  # 10
        (4.514, 1.25, None),
        (22.886, 3.1, (1.76753, 49.3)),
        (-22.652, 0.2, None),
        (INF, d14, None),
        (20.375, 1.9, (1.60311, 60.6)),  # 15
        (-227.361, d16, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243370B2/example-6")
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

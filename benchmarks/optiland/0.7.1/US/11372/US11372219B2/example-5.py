"""US11372219B2/example-5: zoom lens, 17 elements, 9.01 to 24 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d12, d13, d19, d25, d28
    1: (9.01, 4.12, 67.4, 31.1, 0.94, 2.75, 2.22, 7.33),
    2: (18.07, 4.12, 50.13, 6.48, 1.07, 2.62, 3.31, 23.06),
    3: (24.0, 4.12, 42.04, 0.73, 0.93, 2.75, 3.67, 33.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.737337, -2.31563e-06, -5.2613e-09, 1.69229e-11, -4.97111e-14, 4.36407e-17, -1.23662e-20),
    3: (0.0, -1.18734e-06, 1.78311e-08, -4.10347e-11, 5.59043e-14, -4.2972e-17, 1.38568e-20),
    5: (0.0, -9.31815e-06, -1.4459e-09, -7.95301e-11, 2.2829e-13, -2.26814e-16, 5.83121e-20),
    28: (0.0, 5.12114e-05, 2.76391e-08, 2.27567e-09, -5.39353e-11, 4.1542e-13, -1.25628e-15),
}  # fmt: skip


def rows(d12, d13, d19, d25, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (50.321, 2.9, (1.61544, 44.6)),  # 1
        (20.976, 12.69, None),
        (82.349, 2.3, (1.53775, 74.7)),
        (29.492, 6.15, None),
        (31.456, 2.1, (2.00069, 25.5)),  # 5
        (22.861, 5.2, None),
        (44.414, 1.3, (2.0509, 26.9)),
        (21.405, 9.21, None),
        (-45.664, 1.15, (1.59522, 67.7)),
        (56.056, 0.15, None),  # 10
        (39.931, 6.34, (1.85478, 24.8)),
        (-77.347, d12, None),
        (INF, d13, None),  # 13: stop
        (31.834, 0.65, (1.95906, 17.5)),
        (14.0, 6.09, (1.85025, 30.1)),  # 15
        (-240.881, 0.87, None),
        (-41.593, 0.65, (1.883, 40.8)),
        (20.971, 4.77, (1.92286, 20.9)),
        (-109.959, d19, None),
        (16.014, 0.95, (2.0509, 26.9)),  # 20
        (12.492, 7.56, (1.497, 81.5)),
        (-77.792, 0.15, None),
        (19.037, 0.95, (2.0509, 26.9)),
        (10.689, 6.81, (1.497, 81.5)),
        (210.395, d25, None),  # 25
        (-67.49, 1.18, (1.90043, 37.4)),
        (23.987, 4.37, (1.497, 81.5)),
        (-72.489, d28, None),
        (-96.572, 5.85, (1.804, 46.6)),
        (-37.459, 11.45, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11372219B2/example-5")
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

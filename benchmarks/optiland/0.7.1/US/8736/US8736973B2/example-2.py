"""US8736973B2/example-2: zoom lens, 7 elements, 4.9 to 19 mm, f/2.06 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (4.9, 2.06, 34.76, 14.63, 3.04, 2.27),
    2: (9.63, 4.6, 21.92, 6.02, 9.48, 2.18),
    3: (19.0, 5.7, 11.53, 1.62, 21.98, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -4.96945e-05, 9.80089e-07, -2.93189e-09, 0.0),
    2: (-1.8475, 8.96608e-04, -1.32261e-05, 3.8856e-07, -4.26518e-09),
    6: (0.0666357, -1.78667e-04, 2.32749e-06, 2.74312e-07, 1.90745e-08),
    7: (-713.425, 1.81194e-04, 1.34182e-05, 7.1095e-07, 0.0),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (12734.763, 1.1, (1.84954, 40.1)),  # 1
        (5.371, 2.47, None),
        (10.589, 1.6, (1.92286, 18.9)),
        (23.646, d4, None),
        (INF, 0.5, None),  # 5: stop
        (6.488, 2.3, (1.7433, 49.3)),
        (272.676, 0.3, None),
        (7.143, 1.75, (1.8061, 40.9)),
        (-29.354, 0.5, (2.00069, 25.5)),
        (4.173, 1.45, None),  # 10
        (12.296, 1.2, (1.83481, 42.7)),
        (95.801, 1.3, None),
        (INF, d13, None),
        (14.891, 1.7, (1.58313, 59.4)),
        (-35.565, d15, None),  # 15
        (INF, 0.95, (1.51633, 64.1)),
        (INF, 1.05, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736973B2/example-2")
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

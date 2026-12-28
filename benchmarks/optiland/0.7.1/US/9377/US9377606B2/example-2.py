"""US9377606B2/example-2: zoom lens, 14 elements, 11.3 to 17.46 mm, f/4.64 to 5.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d10, d26
    1: (11.3, 4.64, 50.34, 14.37, 35.0),
    2: (15.06, 5.28, 42.15, 5.35, 42.24),
    3: (17.46, 5.69, 37.98, 1.62, 46.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.475949, -2.14159e-05, -6.6061e-08, -2.73069e-10, 1.0312e-12, -4.58549e-15),
    26: (0.0, 6.77849e-06, -2.381e-07, 6.64682e-09, -1.14977e-10, 6.72515e-13),
}  # fmt: skip


def rows(d10, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (67.024, 2.0, (1.51633, 64.1)),  # 1
        (19.596, 0.07, None),
        (19.534, 2.2, (1.52996, 55.8)),
        (12.851, 15.0, None),
        (36.072, 0.9, (1.83481, 42.7)),  # 5
        (10.799, 5.36, None),
        (-18.784, 0.8, (1.59522, 67.7)),
        (-77.361, 0.15, None),
        (30.49, 3.06, (1.72047, 34.7)),
        (-43.008, d10, None),  # 10
        (-46.868, 1.05, (1.48749, 70.2)),
        (-28.621, 1.55, None),
        (22.743, 0.8, (1.83481, 42.7)),
        (9.162, 3.16, (1.54814, 45.8)),
        (-29.837, 2.05, None),  # 15
        (INF, 3.38, None),  # 16: stop
        (-16.362, 0.8, (1.91082, 35.3)),
        (15.294, 2.91, (1.72151, 29.2)),
        (-21.362, 0.19, None),
        (22.594, 3.25, (1.497, 81.5)),  # 20
        (-15.93, 1.3, None),
        (84.915, 0.8, (1.91082, 35.3)),
        (29.661, 3.57, None),
        (146.421, 0.9, (1.91082, 35.3)),
        (12.713, 6.08, (1.58313, 59.4)),  # 25
        (-21.551, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9377606B2/example-2")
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

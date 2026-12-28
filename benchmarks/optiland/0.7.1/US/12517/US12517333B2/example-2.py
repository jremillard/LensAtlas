"""US12517333B2/example-2: zoom lens, 8 elements, 24.72 to 48.52 mm, f/4.64 to 6.49. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d13, d16, d18
    1: (24.72, 4.64, 36.09, 30.74, 7.26, 11.25, 16.96),
    2: (36.55, 5.88, 28.56, 11.26, 7.81, 10.7, 26.55),
    3: (48.52, 6.49, 23.01, 1.09, 8.06, 10.44, 36.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.74257e-06, -2.46696e-09, 7.75729e-11, -3.31377e-13, 8.09051e-16),
    17: (0.0, -8.76708e-05, 1.10417e-07, 2.08926e-09, -3.00779e-11, 1.05365e-13),
    18: (0.0, -8.0541e-05, 2.07802e-07, 2.03128e-10, -8.66422e-12, 2.90115e-14),
}  # fmt: skip


def rows(d6, d13, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (194.836, 1.4, (1.63854, 55.4)),  # 1
        (19.216, 7.45, None),
        (97.731, 3.3, (1.5311, 55.9)),
        (50.481, 0.15, None),
        (25.378, 3.36, (1.74077, 27.8)),  # 5
        (40.484, d6, None),
        (28.994, 1.78, (1.95375, 32.3)),
        (-2837.037, 4.32, None),
        (-36.87, 0.55, (1.8081, 22.8)),
        (26.363, 0.35, None),  # 10
        (61.033, 1.82, (1.8515, 40.8)),
        (-30.9, 2.06, None),
        (INF, d13, None),  # 13: stop
        (INF, 9.45, None),
        (-87.219, 2.77, (1.48749, 70.2)),  # 15
        (-22.88, d16, None),
        (-140.744, 3.55, (1.5311, 55.9)),
        (244.765, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12517333B2/example-2")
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

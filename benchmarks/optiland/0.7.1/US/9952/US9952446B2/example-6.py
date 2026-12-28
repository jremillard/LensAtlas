"""US9952446B2/example-6: zoom lens, 15 elements, 17.66 to 135.81 mm, f/1.85 to 3.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d14, d22, d25
    1: (17.66, 1.85, 9.64, 1.4, 18.8, 3.28, 5.37),
    2: (54.67, 2.83, 3.14, 12.83, 7.37, 7.03, 1.62),
    3: (135.81, 3.91, 1.27, 18.72, 1.49, 1.0, 7.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.419849, -5.61616e-05, 2.28336e-07, 7.2549e-11),
    17: (-3.98168, 6.97491e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d14, d22, d25):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (251.23, 2.3, (1.48749, 70.2)),  # 1
        (-174.561, 0.15, None),
        (27.272, 5.98, (1.497, 81.5)),
        (112.64, 0.15, None),
        (25.695, 4.52, (1.497, 81.5)),  # 5
        (71.7, 4.44, None),
        (19.249, 4.72, (1.48749, 70.2)),
        (-376.639, 1.0, (1.91082, 35.3)),
        (14.245, d9, None),
        (28.804, 0.6, (2.001, 29.1)),  # 10
        (9.048, 3.29, None),
        (-9.356, 0.5, (1.6968, 55.5)),
        (16.344, 1.19, (1.95906, 17.5)),
        (-96.366, d14, None),
        (INF, 1.5, None),  # 15: stop
        (11.416, 4.61, (1.58313, 59.4)),
        (-28.7, 1.12, None),
        (18.972, 0.6, (2.00069, 25.5)),
        (8.356, 3.68, (1.48749, 70.2)),
        (74.522, 0.69, None),  # 20
        (33.681, 2.2, (1.48749, 70.2)),
        (-23.227, d22, None),
        (49.591, 1.71, (1.95906, 17.5)),
        (-15.398, 0.5, (2.001, 29.1)),
        (11.205, d25, None),  # 25
        (12.011, 1.76, (1.60342, 38)),
        (-169.396, 2.0, None),
        (INF, 2.34, (1.51633, 64.1)),
        (INF, 3.3, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9952446B2/example-6")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

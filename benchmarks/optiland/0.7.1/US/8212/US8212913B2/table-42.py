"""US8212913B2/table-42: zoom lens, 12 elements, 4.754 to 82.547 mm, f/2.92 to 4.56. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7536, 2.91683, 38.5704, 0.6, 30.24, 6.665, 5.4567, 0.880976),
    2: (33.0039, 3.4651, None, 25.4734, 3.6628, 5.1475, 12.081, 0.872199),
    3: (82.5469, 4.56445, None, 32.038, 2.1, 20.0598, 3.5091, 0.887866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.88664e-06, -5.20387e-07, 6.59968e-09, -4.96316e-11),
    16: (0.0, -2.33956e-04, -2.65008e-06, -2.02882e-07, 3.84967e-09),
    19: (0.0, -5.78616e-05, 2.04386e-06, -3.51185e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (52.01477, 1.15, (2.2, 24)),  # 1
        (33.82397, 4.887, (1.497, 81.6)),
        (-974.8757, 0.15, None),
        (30.0911, 3.633, (1.7716, 45.4)),
        (87.92091, d5, None),  # 5
        (24.93959, 0.7, (2, 40)),
        (8.51943, 4.254, None),
        (-18.76832, 0.8, (2, 40)),
        (19.54481, 1.4498, None),
        (24.04482, 1.728, (1.99537, 20.7)),  # 10
        (-51.31582, 0.45, (1.49804, 69.2)),
        (-55.39576, d12, None),
        (INF, 1.2, None),  # 13: stop
        (8.62229, 1.673, (1.7263, 53.7)),
        (227.60274, 1.5554, None),  # 15
        (9.82918, 2.0491, (1.75148, 48.6)),
        (-9.91647, 0.6588, (1.82007, 32.2)),
        (5.88545, d18, None),
        (12.299, 2.5, (1.48872, 70.2)),
        (-14.71787, 0.45, (1.82329, 24.4)),  # 20
        (-22.92614, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8212913B2/table-42")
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

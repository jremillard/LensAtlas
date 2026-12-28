"""US8576494B2/embodiment-1: zoom lens, 23 elements, 8 to 132 mm, f/1.88 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d12, d21, d24, d45
    1: (8.0, 1.88, 34.51, 0.38, 38.5, 5.26, 7.527139),
    2: (32.48, 1.88, 9.61, 29.97, 4.88, 9.28, 7.537923),
    3: (132.0, 2.5, 2.39, 42.18, 0.77, 1.19, 7.529997),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    13: (-5092.01, -1.61689e-06, 4.00985e-05, -1.92698e-06, -1.5347e-08, 2.21125e-08, -4.42023e-09, 4.06509e-10, -7.20166e-12, -1.17225e-12, 5.37473e-14),
}  # fmt: skip


def rows(d12, d21, d24, d45):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-194.1, 2.2, (1.84666, 23.8)),  # 1
        (92.143, 4.52, None),
        (104.97, 8.46, (1.43875, 95)),
        (-1944.773, 0.5, None),
        (1583.212, 7.77, (1.84666, 23.8)),  # 5
        (-141.639, 6.16, None),
        (147.739, 6.95, (1.43387, 95.1)),
        (-419.036, 0.15, None),
        (87.704, 9.18, (1.43387, 95.1)),
        (-323.707, 0.15, None),  # 10
        (44.477, 7.43, (1.43875, 95)),
        (119.258, d12, None),
        (380.874, 1.0, (2.0033, 28.3)),
        (12.885, 4.49, None),
        (-17.048, 4.67, (1.92286, 18.9)),  # 15
        (-10.67, 0.75, (1.883, 40.8)),
        (-1970.51, 0.3, None),
        (48.341, 5.22, (1.62588, 35.7)),
        (-19.189, 0.93, None),
        (-14.733, 0.75, (1.883, 40.8)),  # 20
        (-19.912, d21, None),
        (-24.069, 0.75, (1.755, 52.3)),
        (49.851, 2.91, (1.84649, 23.9)),
        (-285.87, d24, None),
        (INF, 1.63, None),  # 25: stop
        (171.561, 4.79, (1.67003, 47.2)),
        (-33.421, 0.2, None),
        (64.284, 3.1, (1.48749, 70.2)),
        (-300.791, 0.15, None),
        (70.545, 6.14, (1.50127, 56.5)),  # 30
        (-30.027, 1.2, (1.883, 40.8)),
        (-1145.653, 32.0, None),
        (72.712, 6.34, (1.497, 81.5)),
        (-37.239, 0.47, None),
        (-72.757, 1.4, (1.83403, 37.2)),  # 35
        (23.509, 6.38, (1.48749, 70.2)),
        (-416.047, 2.67, None),
        (59.003, 6.54, (1.50127, 56.5)),
        (-25.474, 1.4, (1.883, 40.8)),
        (-62.88, 1.4, None),  # 40
        (45.276, 4.82, (1.50127, 56.5)),
        (-66.169, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8576494B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

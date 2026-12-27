"""US8184388B2/example-2: zoom lens, 10 elements, 6.511 to 31.024 mm, f/3.3 to 4.98. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d15, d17
    1: (6.5107, 3.3, 33.23145, 0.41, 8.9327, 3.83008, 3.16438),
    2: (14.0231, 4.4929, None, 4.49216, 4.69206, 9.02604, 2.78514),
    3: (31.0245, 4.9756, None, 10.39507, 0.87485, 10.96032, 3.03798),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.3595, 5.9814e-06, 4.99e-07, -1.1886e-08, 9.183e-11),
    4: (-71.6612, 1.2045e-06, 1.3605e-05, -7.642e-08, -2.4071e-09),
    5: (0.1289, 1.9812e-03, -1.7716e-04, 1.2918e-05, -1.7889e-07),
    10: (-4.1034, 2.3755e-03, -5.9586e-05, 2.2516e-05, -1.287e-06),
    11: (5.0838, 1.8011e-03, 1.1463e-05, 1.8524e-05, -5.6828e-07),
    16: (-3737.5621, 8.8071e-04, -1.0053e-04, 6.3827e-06, -1.5565e-07),
}  # fmt: skip


def rows(d3, d8, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (14.2647, 0.8, (1.84666, 23.78)),  # 1
        (10.2219, 3.07, (1.58233, 59.3)),
        (-161.1296, d3, None),
        (-15.1051, 0.7, (1.52542, 55.78)),
        (7.4083, 2.9508, None),  # 5
        (-6.0769, 0.41, (1.61772, 49.81)),
        (500.899, 1.1588, (1.92286, 18.9)),
        (-16.9559, d8, None),
        (INF, -0.1, None),  # 9: stop
        (6.3877, 2.2469, (1.58233, 59.3)),  # 10
        (-14.9638, 0.2, None),
        (4.1096, 1.4407, (1.48749, 70.23)),
        (4.696, 0.4076, (1.63387, 23.38)),
        (7.0395, 0.4, (2.14352, 17.77)),
        (3.4743, d15, None),  # 15
        (60.0684, 1.9, (1.53113, 55.8)),
        (-10.814, d17, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8184388B2/example-2")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

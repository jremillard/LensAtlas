"""US10133085B2/example-1: zoom lens, 17 elements, 12.283 to 98.501 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d23, d30
    1: (12.283, 4.08, 41.6, 0.6, 42.474, 1.984, 2.963, 16.324373),
    2: (34.65, 4.08, None, 15.147, 9.145, 14.012, 9.511, 16.325914),
    3: (98.501, 4.078, None, 69.59, 1.094, 19.446, 20.57, 16.331057),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.7729e-06, 8.2311e-08, -4.01e-10, 6.4707e-13),
    7: (0.0, -9.0338e-06, 4.851e-08, 4.9964e-10, -4.67e-12),
    14: (0.0, 5.8905e-06, 1.3995e-08, -1.551e-11, 0.0),
    15: (0.0, 3.944e-05, 2.4403e-08, -6.7933e-11, 0.0),
    21: (0.0, -2.0409e-06, 7.5819e-10, 2.9761e-11, 0.0),
    26: (0.0, -1.8749e-06, 6.5424e-09, -7.2311e-12, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d23, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (111.91, 2.25, (1.85478, 24.8)),  # 1
        (84.831, 6.888, (1.497, 81.54)),
        (1062.746, 0.15, None),
        (81.135, 4.788, (1.497, 81.54)),
        (191.519, d5, None),  # 5
        (459.062, 1.5, (1.88202, 37.22)),
        (17.961, 7.677, None),
        (-29.044, 1.0, (1.70154, 41.24)),
        (26.622, 6.689, (2.00069, 25.46)),
        (-36.383, 1.886, None),  # 10
        (-21.481, 1.0, (1.883, 40.76)),
        (-55.189, d12, None),
        (INF, 1.0, None),  # 13: stop
        (26.975, 3.79, (1.58313, 59.38)),
        (-2309.789, 5.234, None),  # 15
        (-424.469, 3.909, (1.497, 81.54)),
        (-27.528, 0.2, None),
        (57.112, 1.0, (1.74077, 27.79)),
        (18.222, 7.206, (1.497, 81.54)),
        (-41.721, d20, None),  # 20
        (189.338, 0.9, (1.8061, 40.92)),
        (13.844, 2.196, (1.8081, 22.76)),
        (22.154, d23, None),
        (52.938, 4.732, (1.497, 81.54)),
        (-37.941, 2.395, None),  # 25
        (338.438, 0.9, (1.8061, 40.92)),
        (20.646, 1.96, (1.8081, 22.76)),
        (24.756, 1.595, None),
        (27.418, 5.491, (1.48749, 70.23)),
        (-65.872, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10133085B2/example-1")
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

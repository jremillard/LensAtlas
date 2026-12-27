"""US8064144B2/table-7: zoom lens, 12 elements, 4.753 to 82.525 mm, f/2.92 to 4.67. Optiland 0.7.1.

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
    1: (4.7532, 2.91537, 38.5791, 0.6, 30.3595, 6.9274, 5.6506, 0.881066),
    2: (33.0062, 3.36011, None, 25.8935, 3.6537, 4.6762, 11.658, 0.877802),
    3: (82.525, 4.67079, None, 31.8378, 2.1, 21.2415, 3.4581, 0.90556),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.14154e-05, -3.77234e-07, 4.7417e-09, -4.4372e-11),
    16: (0.0, -1.9135e-04, -2.30283e-06, -1.2314e-07, 2.392e-09),
    19: (0.0, -6.46229e-05, 1.80827e-06, -2.76706e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (47.40168, 1.15, (2.2, 24)),  # 1
        (32.7321, 4.6056, (1.497, 81.6)),
        (1811.82817, 0.15, None),
        (29.28012, 3.2545, (1.77209, 45.3)),
        (73.51295, d5, None),  # 5
        (23.77851, 0.7, (2.2, 24)),
        (9.42084, 4.4, None),
        (-22.78173, 0.8, (1.725, 54)),
        (13.93477, 1.725, None),
        (16.62157, 2.1499, (1.92286, 20.9)),  # 10
        (-62.38542, 0.45, (1.725, 54)),
        (60.02022, d12, None),
        (INF, 1.2, None),  # 13: stop
        (8.88082, 1.6568, (1.81328, 37.1)),
        (227.60274, 0.9343, None),  # 15
        (9.98408, 2.1364, (1.73182, 52.5)),
        (-10.72168, 0.45, (1.82217, 27.4)),
        (5.7729, d18, None),
        (12.46093, 2.5, (1.4919, 69.9)),
        (-13.24787, 0.45, (1.847, 23.8)),  # 20
        (-20.44955, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8064144B2/table-7")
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

"""US8786956B2/example-2: zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d22
    1: (9.225, 3.6, 49.536, 23.261, 1.672, 3.216, 1.999321),
    2: (12.728, 3.966, None, 10.827, 3.333, 5.845, 1.997568),
    3: (17.55, 4.627, None, 2.214, 5.147, 10.151, 1.9986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.0214e-04, -6.00174e-07, 2.2442e-09, -4.809e-12, 5.20313e-15, -1.79087e-18),
    2: (0.0, 9.78982e-05, -2.21671e-07, -5.66777e-09, 5.44982e-11, -2.12181e-13, 2.91501e-16),
    16: (0.0, 1.61619e-04, -1.25844e-06, 6.42395e-08, -2.13844e-09, 1.94869e-11, 0.0),
}  # fmt: skip


def rows(d6, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (168.554, 2.6, (1.8086, 40.41)),  # 1
        (22.517, 6.957, None),
        (-60.873, 1.2, (1.6968, 55.48)),
        (15.232, 8.232, None),
        (35.536, 2.139, (1.90366, 31.31)),  # 5
        (141.629, d6, None),
        (13.966, 2.224, (1.51823, 58.96)),
        (-128.31, 1.5, None),
        (INF, 7.567, None),  # 9: stop
        (-11.663, 1.887, (1.834, 37.35)),  # 10
        (-32.179, 0.3, None),
        (12.092, 0.7, (1.7725, 49.65)),
        (7.757, 4.518, (1.497, 81.61)),
        (-17.599, 0.3, None),
        (28.878, 1.5, (1.58313, 59.38)),  # 15
        (-456.367, d16, None),
        (328.981, 0.8, (1.91082, 35.25)),
        (16.445, d18, None),
        (32.73, 3.427, (1.48749, 70.45)),
        (-60.808, 11.0, None),  # 20
        (INF, 3.0, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8786956B2/example-2")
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

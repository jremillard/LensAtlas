"""US8014079B2/table-24: zoom lens, 9 elements, 4.619 to 34.581 mm, f/3.24 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d15, d17, d19
    1: (4.6192, 3.23511, 40.2244, 0.3, 8.8683, 3.15, 4.0014, 4.1268, 0.916646),
    2: (12.6485, 4.16381, None, 7.7109, 2.0155, 3.15, 8.337, 5.6471, 0.947604),
    3: (34.5812, 6.09975, None, 15.0, 0.3026, 1.47, 16.1836, 3.7025, 1.005872),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 8.1115e-06, 2.84868e-07, -7.06629e-09, -1.13294e-11, 2.98224e-12, -3.38291e-14),
    5: (0.0, -3.87772e-04, 1.65802e-05, -8.20777e-07, -5.66424e-08, 8.68245e-14, -9.37322e-14),
    11: (0.0, -4.72136e-04, 1.05944e-04, -1.77011e-05, 1.67716e-06, 2.85858e-11, -5.33065e-16),
    12: (0.0, 1.14793e-03, 1.03858e-04, -1.21012e-05, 1.63381e-06, 8.68837e-14, -5.3736e-16),
    16: (0.0, 5.38048e-04, -1.94053e-05, 7.05384e-07, -4.7553e-08, 0.0, 0.0),
    17: (0.0, 7.12718e-04, -2.24898e-05, -1.43207e-07, -2.2822e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (17.4711, 0.5, (1.84666, 23.8)),  # 1
        (12.7778, 2.7831, (1.58332, 59.1)),
        (-121.2586, d3, None),
        (1074.6777, 0.3, (1.8047, 41)),
        (4.4839, 2.2883, None),  # 5
        (-14.86, 0.3, (1.74993, 45.4)),
        (22.0231, 0.1011, None),
        (11.0967, 1.0173, (1.99537, 20.7)),
        (-582.9581, d9, None),
        (INF, d10, None),  # 10: stop
        (5.0956, 2.2922, (1.51835, 70.3)),
        (-14.4154, 0.1, None),
        (4.4112, 0.9951, (1.61293, 37)),
        (6.4811, 0.3355, (1.99537, 20.7)),
        (3.4525, d15, None),  # 15
        (12.0886, 1.5719, (1.51835, 70.3)),
        (-86.8668, d17, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8014079B2/table-24")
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

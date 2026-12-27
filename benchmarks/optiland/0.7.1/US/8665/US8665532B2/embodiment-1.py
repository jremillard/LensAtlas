"""US8665532B2/embodiment-1: zoom lens, 11 elements, 5.175 to 38.998 mm, f/3.37 to 6.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (5.1747, 3.37355, 39.679, 0.3, 13.7483, 5.4473, 2.3498, 0.585087),
    2: (14.2138, 4.4777, None, 7.1634, 4.4348, 7.3188, 5.6375, 0.564914),
    3: (38.9984, 6.1323, None, 14.5565, 0.3887, 16.0334, 3.5907, 0.536839),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 2.85942e-04, -5.17854e-06, 2.24117e-08, 0.0, 0.0),
    6: (0.0, 2.77898e-04, 4.49772e-06, 1.43029e-06, -6.60172e-08, 1.27352e-09),
    12: (0.0, -1.94634e-04, 1.7017e-05, 5.80854e-06, -3.06144e-10, 0.0),
    13: (0.0, 1.02931e-03, 4.7817e-05, 2.67269e-06, 5.65734e-07, 0.0),
    18: (0.0, -4.58527e-04, 4.00892e-05, -2.59597e-06, 6.99106e-08, -1.44628e-09),
    19: (0.0, -4.48892e-04, 3.47638e-05, -1.78782e-06, 8.14501e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (17.5664, 0.5, (2.00272, 19.3)),  # 1
        (11.9493, 0.01, (1.56732, 42.8)),
        (11.9493, 3.1261, (1.72342, 38)),
        (178.3498, d4, None),
        (167.2446, 0.3, (1.8047, 41)),  # 5
        (5.6248, 2.7826, None),
        (-13.1719, 0.4, (1.7725, 49.6)),
        (144.9774, 0.15, None),
        (14.9494, 0.9549, (1.94595, 18)),
        (191.9084, d10, None),  # 10
        (INF, 0.625, None),  # 11: stop
        (5.5595, 2.277, (1.51776, 69.9)),
        (-13.0871, 0.15, None),
        (5.454, 1.9451, (1.6968, 55.5)),
        (-42.8344, 0.01, (1.56732, 42.8)),  # 15
        (-42.8344, 0.3, (1.90366, 31.3)),
        (3.836, d17, None),
        (9.2504, 1.5301, (1.5441, 56.1)),
        (34.6524, d19, None),
        (INF, 0.78, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665532B2/embodiment-1")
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

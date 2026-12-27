"""US8212913B2/table-39: zoom lens, 12 elements, 4.752 to 82.53 mm, f/2.92 to 4.44. Optiland 0.7.1.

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
    1: (4.752, 2.91585, 38.5721, 0.6, 28.0698, 6.799, 5.2435, 0.880862),
    2: (32.9986, 3.3118, None, 25.1697, 4.0584, 6.1143, 11.1036, 0.875073),
    3: (82.5303, 4.44405, None, 30.7096, 2.1, 19.8152, 3.4581, 0.884561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 9.54653e-05, -1.48599e-06, 9.88263e-09, -2.5981e-11),
    7: (0.0, 6.45252e-05, -8.51513e-07, 2.14504e-08, -1.43319e-09),
    16: (0.0, -4.16963e-04, -8.9612e-06, -2.32174e-07, -7.30842e-09),
    19: (0.0, -5.84806e-05, 1.59501e-06, -2.21962e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (52.59842, 1.15, (2.2, 24)),  # 1
        (34.4796, 5.1582, (1.497, 81.6)),
        (-352.90042, 0.15, None),
        (29.63743, 3.7315, (1.75367, 48.2)),
        (86.50685, d5, None),  # 5
        (93.63364, 1.4, (1.8047, 41)),
        (7.29761, 4.4, None),
        (-18.62041, 0.8, (1.725, 54)),
        (17.2413, 0.9865, None),
        (19.33656, 1.4587, (2.2, 24)),  # 10
        (-363.93562, 0.55, (1.725, 54)),
        (151.08215, d12, None),
        (INF, 1.2, None),  # 13: stop
        (7.20848, 1.924, (1.53675, 65.6)),
        (361.36121, 2.5163, None),  # 15
        (10.868, 1.9556, (1.71566, 49)),
        (-8.08887, 0.4492, (1.79373, 34.4)),
        (7.66859, d18, None),
        (11.95119, 2.8874, (1.4962, 69.4)),
        (-13.35872, 0.5498, (1.847, 23.8)),  # 20
        (-21.36569, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8212913B2/table-39")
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

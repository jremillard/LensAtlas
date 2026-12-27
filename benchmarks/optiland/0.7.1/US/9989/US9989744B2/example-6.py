"""US9989744B2/example-6: zoom lens, 16 elements, 10.3 to 96.999 mm, f/3.5 to 5.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d17, d23, d28
    1: (10.30001, 3.5, 39.90076, 1.99991, 18.5344, 3.76478, 3.54181, 8.01786, 14.702843),
    2: (49.99971, 5.2, None, 30.68218, 4.14191, 2.96318, 4.34341, 3.30678, 35.077285),
    3: (96.99932, 5.62, None, 41.26022, 2.0, 1.4, 5.90655, 3.30001, 37.114516),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.45801e-05, -1.3852e-07, -5.59965e-11, 1.2603e-11),
    21: (0.0, 1.74477e-06, 1.28096e-07, -2.63692e-09, 0.0),
    24: (0.0, -1.22983e-05, 1.47314e-07, -5.48742e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d17, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (149.8692, 1.6, (1.949665, 27.56)),  # 1
        (44.3736, 6.8398, (1.49782, 82.51)),
        (-243.5058, 0.1, None),
        (45.3756, 5.3508, (1.8679, 41.78)),
        (311.4136, d5, None),  # 5
        (89.0243, 1.2, (1.83481, 42.73)),
        (8.49, 3.7581, None),
        (-15.7255, 1.0, (1.83481, 42.73)),
        (250.0, 0.1, None),
        (25.2749, 3.2925, (1.80809, 22.74)),  # 10
        (-17.475, 0.548, None),
        (-12.6196, 1.0, (1.816, 46.59)),
        (-33.4252, d13, None),
        (INF, d14, None),  # 14: stop
        (29.1681, 1.0, (1.889044, 39.77)),  # 15
        (18.2404, 3.2071, (1.593125, 66.16)),
        (-26.5261, d17, None),
        (14.2857, 3.5654, (1.49782, 82.51)),
        (-21.9776, 1.0, (1.902, 25.23)),
        (-82.8398, 2.2052, None),  # 20
        (-52.3071, 1.0, (1.848976, 43.01)),
        (9.1414, 2.6915, (1.95, 29.37)),
        (25.8642, d23, None),
        (35.4414, 3.335, (1.58913, 61.22)),
        (-21.3191, 0.3, None),  # 25
        (42.31, 4.4029, (1.58144, 40.98)),
        (-10.1979, 1.2, (1.954, 33.46)),
        (-300.4717, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9989744B2/example-6")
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

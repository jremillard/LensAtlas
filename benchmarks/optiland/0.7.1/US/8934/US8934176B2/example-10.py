"""US8934176B2/example-10: zoom lens, 11 elements, 10.3 to 29.1 mm, f/3.57 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d21
    1: (10.3, 3.57, 38.725, 22.2705, 19.735089),
    2: (17.3, 4.27, None, 9.2305, 28.113057),
    3: (29.1, 5.8, None, 1.45, 42.23503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.8688, 2.2426e-04, -1.1858e-07, 2.0865e-09, 0.0),
    9: (0.5382, -4.3414e-05, 1.8507e-08, -3.1873e-08, 9.2225e-10),
    12: (0.0, 6.9511e-05, 8.0932e-07, -2.7525e-09, 0.0),
    21: (0.0, 7.5377e-05, 6.6313e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (18.4021, 1.3, (1.85135, 40.1)),  # 1
        (9.466, 5.19, None),
        (106.6621, 1.0, (1.883, 40.76)),
        (12.492, 1.75, None),
        (18.3528, 1.77, (1.84666, 23.78)),  # 5
        (28.948, 0.65, None),
        (17.1399, 2.08, (1.80809, 22.79)),
        (32.7787, d8, None),
        (15.0062, 0.8, (1.83441, 37.28)),
        (9.931, 1.7, (1.741, 52.67)),  # 10
        (36.5917, 4.24, None),
        (20.2806, 1.24, (1.58913, 61.25)),
        (519.9944, 0.8, None),
        (INF, 1.0, None),  # 14: stop
        (33.1718, 2.09, (1.6172, 54.01)),  # 15
        (-13.7, 1.0, (1.74077, 27.78)),
        (-47.2996, 0.81, None),
        (INF, 1.0, None),
        (-12.0144, 0.8, (1.834, 37.16)),
        (10.7146, 3.37, (1.73077, 40.5)),  # 20
        (-14.3627, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8934176B2/example-10")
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

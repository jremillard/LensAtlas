"""US7869136B2/example-10: zoom lens, 17 elements, 4.67 to 93.13 mm, f/2.85 to 5.15. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d27
    1: (4.67, 2.85, 38.89, 1.0, 25.51, 1.67, 4.63),
    2: (20.84, 4.4, None, 19.61, 8.65, 16.59, 6.26),
    3: (93.13, 5.15, None, 37.43, 2.3, 27.97, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -8.03513e-05, -1.67633e-06, 9.30749e-08, -1.8376e-09, 0.0),
    16: (0.0, -8.77784e-05, -1.01116e-06, 5.6418e-08, -2.23368e-09, 3.59187e-11),
    22: (0.0, -2.17277e-04, 5.36299e-06, -5.28517e-07, 1.1033e-08, -1.3725e-10),
    23: (0.0, -1.09771e-04, 5.91402e-06, -5.0913e-07, 8.38419e-09, -4.36735e-11),
    28: (0.0, 6.78553e-04, -1.66161e-05, -1.54939e-06, 2.20507e-08, 0.0),
    29: (0.0, 1.05976e-03, -1.53037e-05, -3.28541e-06, 7.26883e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d27):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (60.43, 4.03, (1.497, 81.54)),  # 1
        (3560.059, 0.1, None),
        (37.9, 1.14, (1.94595, 17.98)),
        (24.736, 0.73, (1.69952, 16.99)),
        (27.816, 4.15, (1.72, 43.69)),  # 5
        (93.987, d6, None),
        (96.799, 1.1, (1.883, 40.76)),
        (8.027, 4.79, None),
        (-46.254, 0.8, (1.883, 40.76)),
        (12.396, 0.01, (1.514, 42.83)),  # 10
        (12.396, 4.87, (1.78472, 25.68)),
        (-12.684, 1.15, None),
        (-11.499, 0.8, (1.7725, 49.6)),
        (-173.275, d14, None),
        (INF, 1.3, None),  # 15: stop
        (10.743, 4.93, (1.58913, 61.14)),
        (-78.051, 0.1, None),
        (28.041, 2.77, (1.84666, 23.78)),
        (10.392, 1.42, None),
        (13.283, 3.12, (1.497, 81.54)),  # 20
        (-36.985, 0.64, None),
        (77.099, 1.36, (1.53071, 55.69)),
        (46.336, d23, None),
        (19.13, 2.68, (1.497, 81.54)),
        (-119.09, 0.01, (1.514, 42.83)),  # 25
        (-119.09, 0.82, (1.804, 46.57)),
        (76.031, d27, None),
        (147.374, 1.63, (1.53071, 55.69)),
        (-67.939, 1.09, None),
        (INF, 4.0, (1.5168, 64.2)),  # 30
        (INF, 1.03, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7869136B2/example-10")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

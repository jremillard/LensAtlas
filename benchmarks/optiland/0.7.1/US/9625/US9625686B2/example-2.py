"""US9625686B2/example-2: zoom lens, 15 elements, 10.3 to 96.98 mm, f/3.5 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d27
    1: (10.3, 3.5, 39.855, 2.317, 18.962, 5.643, 13.538394),
    2: (49.99, 5.2, None, 38.392, 5.444, 3.306, 36.000951),
    3: (96.98, 5.67, None, 51.572, 2.4, 3.427, 44.005601),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.66e-05, 1.53e-07, -4.44e-09, 5.56e-11),
    23: (0.0, -5.7e-05, 6.19e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (214.935, 1.6, (1.95366, 30.27)),  # 1
        (60.293, 6.14, (1.49782, 82.51)),
        (-216.386, 0.1, None),
        (59.192, 4.825, (1.81023, 46.17)),
        (516.132, d5, None),  # 5
        (32.741, 1.2, (1.882997, 40.76)),
        (8.577, 4.007, None),
        (-15.726, 1.2, (1.83905, 43.75)),
        (46.418, 0.1, None),
        (21.908, 3.623, (1.84666, 23.78)),  # 10
        (-16.185, 0.601, None),
        (-11.861, 1.2, (1.882997, 40.76)),
        (-33.094, d13, None),
        (24.8, 2.781, (1.754999, 52.31)),
        (-39.736, 0.5, None),  # 15
        (INF, 1.6, None),  # 16: stop
        (14.646, 3.397, (1.49782, 82.51)),
        (-19.677, 1.2, (1.852045, 25.4)),
        (69.922, 2.144, None),
        (-879.676, 1.2, (1.802688, 46.87)),  # 20
        (8.771, 2.765, (1.876437, 36.6)),
        (23.971, d22, None),
        (17.538, 3.382, (1.49782, 82.51)),
        (-22.122, 0.1, None),
        (712.073, 4.071, (1.625207, 37.14)),  # 25
        (-8.262, 1.2, (1.882997, 40.76)),
        (-97.309, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9625686B2/example-2")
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

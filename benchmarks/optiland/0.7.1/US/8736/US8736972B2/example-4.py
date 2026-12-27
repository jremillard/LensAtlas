"""US8736972B2/example-4: zoom lens, 11 elements, 2.96 to 6.96 mm, f/3.54 to 5.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d17, d20
    1: (2.96, 3.54, 55.41, 13.22754, 3.51517, 3.88606),
    2: (4.1, 4.3, None, 9.20338, 8.42539, 3.0),
    3: (6.96, 5.29, None, 1.24966, 9.43976, 9.93936),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.9198e-04, -1.96234e-05, 1.86478e-07, -6.98907e-10),
    2: (0.0, 9.36261e-04, 1.883e-05, -9.38647e-07, 8.65219e-09),
    9: (0.0, -6.00443e-05, 1.9704e-06, 0.0, 0.0),
    11: (0.0, -2.77742e-04, -1.89349e-06, 0.0, 0.0),
    21: (0.0, -1.67697e-03, 9.66606e-05, -5.75704e-06, 1.20602e-07),
}  # fmt: skip


def rows(d9, d17, d20):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (36.3318, 0.8, (1.851348, 40.1)),  # 1
        (6.776, 2.8, None),
        (15.7352, 0.6, (1.883, 40.8)),
        (9.3516, 1.54, None),
        (INF, 7.5, (1.804, 46.57)),  # 5
        (INF, 1.0, None),
        (-11.7332, 1.85, (1.883, 40.8)),
        (38.2677, 2.2, (1.821145, 24.05)),
        (-14.726, d9, None),
        (INF, 0.3, None),  # 10: stop
        (6.0463, 2.0, (1.58313, 59.46)),
        (-21.82, 0.8, None),
        (11.512, 2.0, (1.496997, 81.6)),
        (-5.8738, 0.55, (1.834001, 37.34)),
        (5.9946, 0.73, None),  # 15
        (15.2923, 0.94, (1.693504, 53.34)),
        (-33.0389, d17, None),
        (17.8239, 2.36, (1.496997, 81.6)),
        (-9.7954, 0.52, (1.69895, 30.05)),
        (-21.6183, d20, None),  # 20
        (14.3485, 1.28, (1.5311, 55.91)),
        (-85.1654, 0.5, None),
        (INF, 0.2, (1.5168, 64.19)),
        (INF, 0.4, None),
        (INF, 0.5, (1.5168, 64.19)),  # 25
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736972B2/example-4")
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

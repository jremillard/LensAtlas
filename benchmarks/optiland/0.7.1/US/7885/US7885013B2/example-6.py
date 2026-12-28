"""US7885013B2/example-6: zoom lens, 10 elements, 5.12 to 49.12 mm, f/3.31 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (5.12, 3.31, 40.01, 0.2, 16.21, 3.53, 3.69),
    2: (8.82, 4.22, 23.51, 3.69, 12.0, 8.15, 3.3),
    3: (15.93, 5.07, 13.39, 8.52, 8.32, 12.37, 3.49),
    4: (28.29, 5.81, 7.72, 13.2, 5.37, 15.72, 3.34),
    5: (49.12, 6.0, 4.485, 17.05, 1.25, 16.45, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.47947e-06, -1.14895e-10, -7.3427e-11, 2.62802e-13),
    6: (0.487, 6.04053e-05, 7.39262e-06, -3.44043e-07, 2.04347e-09),
    9: (-2.956, -3.3864e-04, -8.97078e-07, 6.18615e-08, -5.19623e-09),
    11: (0.983, -1.18677e-03, -3.05018e-05, -3.05952e-06, 5.76584e-08),
    12: (-9.993, 4.92954e-04, 2.24028e-05, -3.36465e-06, 5.75191e-07),
    16: (0.0, 6.91126e-05, -1.44097e-06, 0.0, 0.0),
    17: (0.0, 9.8041e-05, -3.86622e-06, 4.27893e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (26.198, 0.8, (2.0017, 20.64)),  # 1
        (17.942, 3.62, (1.7725, 49.6)),
        (-154.362, d3, None),
        (-144.967, 0.6, (1.816, 46.62)),
        (5.98, 0.3, (1.63494, 23.22)),  # 5
        (7.011, 2.75, None),
        (-89.617, 1.36, (2.10225, 16.79)),
        (-20.683, 0.7, (1.83481, 42.71)),
        (148.535, d9, None),
        (INF, 0.3, None),  # 10: stop
        (5.462, 2.38, (1.6935, 53.21)),
        (-20.953, 0.1, None),
        (5.602, 1.46, (1.497, 81.54)),
        (39.362, 0.7, (2.0033, 28.27)),
        (3.555, d15, None),  # 15
        (22.339, 2.63, (1.76802, 49.24)),
        (-18.692, d17, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7885013B2/example-6")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

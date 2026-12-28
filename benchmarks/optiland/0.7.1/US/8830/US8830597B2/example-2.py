"""US8830597B2/example-2: zoom lens, 13 elements, 2.55 to 75.18 mm, f/1.85 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d22
    1: (2.55, 1.85, 36.88, 0.3, 25.22, 6.85, 0.97, 7.05),
    2: (21.11, 3.07, 6.09, 18.76, 6.75, 0.95, 6.51, 7.41),
    3: (75.18, 3.5, 1.71, 25.25, 0.26, 0.27, 6.57, 8.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-0.329101, -9.89697e-05, 7.19183e-07, -1.87197e-08, 3.15287e-10, -4.65304e-11),
    16: (-10.6201, 1.37361e-04, 3.10899e-07, 3.75177e-09, -6.14276e-11, -6.89459e-11),
    21: (649081.0, -4.03975e-05, 2.52915e-05, -1.04384e-06, -1.60646e-07, 0.0),
    22: (-0.397997, 1.04662e-04, 1.91884e-05, -1.34853e-06, 5.06561e-07, -8.45556e-08),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (51.787, 1.2, (1.85478, 24.8)),  # 1
        (24.448, 4.0, (1.59522, 67.7)),
        (-5084.796, 0.15, None),
        (28.688, 2.5, (1.804, 46.6)),
        (127.204, d5, None),  # 5
        (-1293.624, 0.8, (1.883, 40.8)),
        (6.262, 1.9, None),
        (118.048, 0.6, (1.83481, 42.7)),
        (11.281, 1.2, None),
        (-17.887, 0.6, (1.804, 46.6)),  # 10
        (128.375, 0.3, None),
        (16.494, 2.0, (1.95906, 17.5)),
        (-153.819, d13, None),
        (INF, d14, None),  # 14: stop
        (9.963, 2.8, (1.55332, 71.7)),  # 15
        (-21.228, 2.6, None),
        (15.014, 0.6, (2.001, 29.1)),
        (7.609, 0.5, None),
        (8.956, 2.5, (1.43875, 94.9)),
        (-10.0, d20, None),  # 20
        (-2344.892, 0.6, (1.55332, 71.7)),
        (6.609, d22, None),
        (8.056, 2.73, (1.59522, 67.7)),
        (-9.731, 0.65, (1.84666, 23.8)),
        (-17.795, 1.87, None),  # 25
        (INF, 1.78, (1.544, 60)),
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8830597B2/example-2")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

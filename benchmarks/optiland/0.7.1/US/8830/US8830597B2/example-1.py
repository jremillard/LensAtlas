"""US8830597B2/example-1: zoom lens, 13 elements, 2.6 to 76.82 mm, f/1.85 to 3.5. Optiland 0.7.1.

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
    1: (2.6, 1.85, 36.33, 0.66, 25.05, 6.73, 0.97, 7.21),
    2: (20.61, 3.07, 6.23, 18.92, 6.79, 1.44, 6.05, 7.4),
    3: (76.82, 3.5, 1.68, 25.33, 0.38, 0.38, 5.99, 8.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-0.331466, -9.40085e-05, 3.91165e-07, 6.00236e-09, 3.75997e-10, -6.47418e-11),
    16: (-10.3245, 1.37361e-04, 3.10899e-07, 3.75177e-09, -3.13924e-10, -6.89459e-11),
    21: (649081.0, -4.46534e-05, 2.64254e-05, -7.40796e-07, -1.81608e-07, 0.0),
    22: (-0.397997, 1.04662e-04, 1.91884e-05, -1.34853e-06, 5.06561e-07, -8.45556e-08),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (55.857, 1.2, (1.85478, 24.8)),  # 1
        (23.237, 4.0, (1.63854, 55.4)),
        (1162.831, 0.15, None),
        (28.334, 2.5, (1.804, 46.6)),
        (133.766, d5, None),  # 5
        (6397.449, 0.8, (1.883, 40.8)),
        (6.289, 1.9, None),
        (118.048, 0.6, (1.83481, 42.7)),
        (11.645, 1.2, None),
        (-18.132, 0.6, (1.804, 46.6)),  # 10
        (119.045, 0.3, None),
        (16.494, 2.0, (1.95906, 17.5)),
        (-329.988, d13, None),
        (INF, d14, None),  # 14: stop
        (9.896, 2.8, (1.55332, 71.7)),  # 15
        (-23.448, 2.6, None),
        (15.263, 0.6, (2.001, 29.1)),
        (7.609, 0.5, None),
        (8.864, 2.5, (1.497, 81.5)),
        (-11.963, d20, None),  # 20
        (-2329.977, 0.6, (1.55332, 71.7)),
        (6.609, d22, None),
        (8.155, 2.73, (1.59522, 67.7)),
        (-9.26, 0.65, (1.84666, 23.8)),
        (-17.795, 1.87, None),  # 25
        (INF, 1.78, (1.544, 60)),
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8830597B2/example-1")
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

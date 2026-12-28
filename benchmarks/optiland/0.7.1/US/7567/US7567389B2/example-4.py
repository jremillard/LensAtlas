"""US7567389B2/example-4: zoom lens, 11 elements, 3.753 to 18.012 mm, f/3.5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d7, d10, d17, d19, d23
    1: (3.753, 3.5, 38.58, 7.0943, 0.4044, 7.6943, 3.3649, 1.4422, 0.498838),
    2: (8.256, 4.675, 18.475, 4.0795, 3.4191, 4.6795, 1.2746, 6.5472, 0.49841),
    3: (18.012, 6.0, 8.789, 0.4, 7.0986, 1.0, 0.9798, 10.5215, 0.498136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -4.2363e-04, -5.6879e-06, 9.9244e-08, -1.1579e-08),
    5: (0.0, -2.3895e-04, -3.3035e-06, 2.2939e-07, -7.7843e-09),
    18: (0.0, -1.1284e-05, -8.0172e-04, 4.4194e-04, -4.5649e-05),
    19: (0.0, 9.383e-04, -1.2695e-03, 5.8122e-04, -6.1016e-05),
    20: (0.0, -2.2838e-03, 8.792e-04, -6.029e-05, 9.8138e-07),
    21: (0.0, -1.0449e-04, 1.2492e-03, -9.8593e-05, 1.9595e-06),
}  # fmt: skip


def rows(d4, d7, d10, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (36.198, 0.7, (1.8047, 40.95)),  # 1
        (5.968, 2.6, None),
        (INF, 8.0, (1.90366, 31.31)),
        (INF, d4, None),
        (9.714, 2.3, (1.6935, 53.39)),  # 5
        (-9.48, 0.4, (1.84666, 23.78)),
        (-14.79, d7, None),
        (-14.509, 0.4, (1.7725, 49.65)),
        (4.69, 1.15, (1.92286, 20.88)),
        (8.924, d10, None),  # 10
        (INF, 0.5, None),  # 11: stop
        (10.423, 1.55, (1.717, 47.99)),
        (-5.256, 0.4, (1.84666, 23.78)),
        (-12.097, 0.1, None),
        (5.7, 1.15, (1.84666, 23.78)),  # 15
        (2.641, 1.75, (1.62004, 36.3)),
        (8.105, d17, None),
        (45.094, 0.7, (1.53048, 55.72)),
        (4.948, d19, None),
        (-61.06, 1.8, (1.607, 27.1)),  # 20
        (-5.056, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7567389B2/example-4")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

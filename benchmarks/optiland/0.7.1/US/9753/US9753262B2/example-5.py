"""US9753262B2/example-5: zoom lens, 9 elements, 12.88 to 48.6 mm, f/2.8 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d13, d17, d19
    1: (12.88, 2.8, 35.45, 29.77, 3.42, 2.71, 0.8),
    2: (23.1, 3.5, 24.37, 12.51, 5.61, 6.53, 4.01),
    3: (48.6, 5.0, 13.03, 0.41, 12.54, 17.71, 5.17),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.13733e-05, -6.65008e-08, 1.25579e-10),
    2: (0.0, -2.26305e-05, 2.41249e-08, -6.972e-10),
    3: (0.0, 4.36681e-06, 8.2551e-08, -7.00216e-11),
    6: (-1.07279, 5.86527e-06, -5.25221e-08, 0.0),
    7: (0.0, 8.68413e-06, -5.85609e-08, 0.0),
    13: (0.0, 0.0, 6.81143e-08, 3.19707e-10),
    16: (0.0, 3.33715e-05, 1.29365e-06, -1.3816e-08),
    17: (0.0, 3.33381e-05, 7.31822e-07, -1.02029e-08),
}  # fmt: skip


def rows(d4, d13, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (-50.467, 1.0, (1.85135, 40.1)),  # 1
        (16.021, 3.0, None),
        (51.134, 2.14, (2.00178, 19.3)),
        (-350.0, d4, None),
        (INF, -0.1, None),  # 5
        (20.562, 2.95, (1.76238, 35.9)),
        (-92.582, 0.5, None),
        (17.542, 3.52, (1.59141, 61)),
        (-224.839, 0.5, (1.87229, 22.1)),
        (16.071, 1.77, None),  # 10
        (INF, 8.5, None),  # 11: stop
        (27.679, 3.36, (1.5938, 60.9)),
        (-39.756, d13, None),
        (38.187, 2.0, (1.54553, 64.4)),
        (INF, 2.16, None),  # 15
        (-13.723, 0.7, (1.85135, 40.1)),
        (293.381, d17, None),
        (68.682, 4.0, (1.83902, 38.4)),
        (-51.872, d19, None),
        (INF, 1.55, (1.51633, 64.1)),  # 20
        (INF, 3.31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9753262B2/example-5")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

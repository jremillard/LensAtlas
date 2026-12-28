"""US8203799B2/example-5: zoom lens, 7 elements, 3.202 to 9.602 mm, f/2.8 to 5.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10
    1: (3.2024, 2.8, 38.6, 5.7586, 0.70762, 1.81426),
    2: (5.52859, 3.7887, 21.7, 2.49827, 3.32057, 1.47518),
    3: (9.60234, 5.5747, 12.9, 0.66791, 6.80144, 0.81259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.8846e-03, 2.2647e-04, 2.3414e-06, -3.9356e-07),
    2: (0.0, -4.8072e-03, 3.0333e-04, 0.0, 0.0),
    3: (0.0, -6.5726e-03, 5.1667e-04, 5.6274e-06, 0.0),
    5: (-1.603, 3.0923e-02, 1.6127e-03, 0.0, 0.0),
    7: (-0.406, -5.61e-02, 1.5153e-01, -1.1741e-01, 0.0),
    8: (0.485, 5.732e-02, -2.8906e-02, 3.1993e-02, 0.0),
    10: (-4.1496, -1.604e-02, 2.057e-03, -1.3561e-04, 0.0),
    11: (-1.4067, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-25.0151, 0.4, (1.53071, 55.69)),  # 1
        (3.9483, 0.5, (1.63387, 23.38)),
        (5.6397, d3, None),
        (INF, -0.2, None),  # 4: stop
        (1.9153, 1.0, (1.53071, 55.69)),  # 5
        (10.0969, 0.1, (1.63387, 23.38)),
        (2.9847, 0.5, (1.53071, 55.69)),
        (6.2567, d8, None),
        (-21.0886, 1.1, (1.53071, 55.69)),
        (-2.5941, d10, None),  # 10
        (-2.8381, 0.4, (1.53071, 55.69)),
        (1205.8829, 0.2, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.31809, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-5")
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

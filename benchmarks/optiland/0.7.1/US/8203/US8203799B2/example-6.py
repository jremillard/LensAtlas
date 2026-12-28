"""US8203799B2/example-6: zoom lens, 7 elements, 3.203 to 9.596 mm, f/2.8 to 5.55. Optiland 0.7.1.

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
    1: (3.20257, 2.8, 38.6, 5.19993, 0.70568, 1.74309),
    2: (5.53312, 3.7911, 21.8, 2.0916, 3.1974, 1.41071),
    3: (9.59604, 5.5507, 12.9, 0.31355, 6.50579, 0.80321),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (3.9252, 4.8716e-04, 2.6521e-04, -7.1478e-06),
    2: (-0.2103, 5.002e-03, -2.4714e-03, 3.4076e-04),
    3: (-0.0579, -1.093e-03, -2.9466e-04, 1.1953e-04),
    5: (-1.8881, 3.7799e-02, 1.8373e-03, 0.0),
    7: (-0.3998, -6.0162e-03, 2.8044e-02, -2.4492e-02),
    8: (2.1715, 4.9777e-02, -7.5507e-04, 1.1901e-02),
    10: (-4.7623, -2.2119e-02, 3.2295e-03, -2.3192e-04),
    11: (-1.4721, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-9.9751, 0.5, (1.53071, 55.69)),  # 1
        (6.5289, 0.25, (1.7629, 15.8)),
        (8.2211, d3, None),
        (INF, -0.2158, None),  # 4: stop
        (1.8751, 1.0, (1.53071, 55.69)),  # 5
        (10.1366, 0.1, (1.7629, 15.8)),
        (4.8643, 0.5, (1.53071, 55.69)),
        (6.702, d8, None),
        (-17.4168, 0.9, (1.53071, 55.69)),
        (-2.4719, d10, None),  # 10
        (-2.4149, 0.4, (1.53071, 55.69)),
        (1263.6385, 0.2, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.31705, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-6")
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

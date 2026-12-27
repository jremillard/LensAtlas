"""US8085477B2/example-4: zoom lens, 6 elements, 3.208 to 8.498 mm, f/2.8 to 4.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d14
    1: (3.20817, 2.8, 38.6, 4.40441, 0.70238, 2.34699, 0.31908),
    2: (5.20791, 3.571, None, 1.99042, 3.3289, 1.76365, 0.31892),
    3: (8.49756, 4.9593, None, 0.49719, 6.38409, 0.79712, 0.31949),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (4.0072, -8.4176e-03, 6.0152e-04, -9.5239e-06),
    2: (-0.2123, 5.9345e-03, -6.9656e-03, 8.9529e-04),
    3: (-0.0963, -1.5661e-02, -6.1079e-04, 2.5551e-04),
    5: (-3.0798, -5.8494e-02, -1.3279e-03, 0.0),
    6: (0.0, -2.0496e-01, -4.6932e-03, -3.5456e-02),
    7: (-0.3207, -5.2269e-02, 1.946e-02, -4.1231e-02),
    8: (-0.0871, 7.0844e-03, 3.6181e-02, -2.366e-02),
    10: (-2.4635, -4.7892e-03, 1.7045e-04, -9.9897e-06),
    11: (-1.839, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (13.6772, 0.6, (1.53071, 55.69)),  # 1
        (2.6296, 0.5, (1.63387, 23.38)),
        (3.0916, d3, None),
        (INF, -0.0962, None),  # 4: stop
        (2.4133, 0.6892, (1.63259, 23.27)),  # 5
        (1.2886, 0.2054, None),
        (1.8724, 0.8301, (1.53071, 55.69)),
        (-3.6942, d8, None),
        (-6.5652, 1.0, (1.53071, 55.69)),
        (-2.3968, d10, None),  # 10
        (-2.5139, 0.4, (1.53071, 55.69)),
        (1943.1013, 0.2, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085477B2/example-4")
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

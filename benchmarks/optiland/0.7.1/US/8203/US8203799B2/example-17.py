"""US8203799B2/example-17: zoom lens, 6 elements, 6.201 to 18.599 mm, f/3.12 to 5.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d7, d12, d14
    1: (6.20135, 3.1152, 35.0, 1.19259, 11.57783, 3.00632, 4.99264),
    2: (10.73772, 4.2339, 19.1, 4.34702, 3.84998, 7.60862, 4.96494),
    3: (18.59931, 5.9, 11.0, 1.0, 0.3, 14.44613, 5.02229),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, -7.6649e-04, 3.739e-05, -5.3476e-07, 0.0),
    6: (1.3251, 4.7769e-04, -4.0941e-05, -9.1099e-07, 1.1856e-07),
    7: (-1.2797, -6.0926e-04, 3.0893e-05, -6.113e-08, 0.0),
    8: (-1.8057, 9.4518e-04, -2.3991e-05, -2.5329e-06, 0.0),
    9: (-1.0, 7.2283e-04, -7.5368e-05, 2.5676e-06, 0.0),
    11: (-0.3348, -3.2566e-03, -1.7964e-05, 1.2113e-05, 0.0),
    12: (-0.883, -3.4462e-03, 1.1323e-04, 2.2955e-05, 0.0),
    14: (-1.0476, 2.7239e-04, -3.6171e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d7, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (26.3916, 0.8, (1.58313, 59.38)),  # 1
        (14.286, 2.2, None),
        (INF, 7.0, (1.90366, 31.31)),
        (INF, d4, None),
        (-26.9917, 0.7, (1.53071, 55.69)),  # 5
        (14.0407, 0.6, (1.63387, 23.38)),
        (23.2719, d7, None),
        (6.3016, 1.2, (1.85135, 40.1)),
        (-19.4608, 0.1, None),
        (INF, 0.2, None),  # 10: stop
        (5.5217, 1.2, (2.10223, 16.77)),
        (2.9744, d12, None),
        (-19.2403, 2.1, (1.7432, 49.34)),
        (-7.4765, d14, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.39539, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-17")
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

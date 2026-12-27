"""US12085700B2/example-4: zoom lens, 12 elements, 15.528 to 33.905 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d8, d16, d19, d23
    1: (15.5281, 4.12286, 55.3379, 30.9559, 0.5539, 6.1245, 16.417935),
    2: (22.9443, 4.11167, None, 13.0941, 0.7541, 6.8905, 24.9417),
    3: (33.9047, 4.12323, None, 1.0, 0.9646, 7.9465, 37.766368),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.358267, -9.15352e-06, -3.04869e-08, 5.17656e-11, -5.8373e-14, 0.0),
    4: (-0.681848, 1.18647e-05, 6.02074e-08, -1.64779e-10, 3.41275e-13, -1.18051e-15),
    9: (0.0, -1.59737e-05, 4.22899e-09, -1.12452e-09, 9.6897e-12, -5.21763e-14),
    10: (0.0, -3.92901e-06, -5.04988e-09, -7.84222e-10, 6.21383e-12, -3.81477e-14),
    15: (0.0, -2.6773e-05, -1.61366e-07, 1.37044e-09, -1.70621e-11, 0.0),
    16: (0.0, -2.47175e-05, -3.01029e-07, 1.48213e-09, -2.91517e-11, 0.0),
}  # fmt: skip


def rows(d8, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (78.8535, 2.5, (1.772, 50)),  # 1
        (17.2952, 4.8859, None),
        (30.1552, 2.6, (1.59349, 67)),
        (17.0441, 13.1202, None),
        (-36.3444, 1.5146, (1.497, 81.6)),  # 5
        (-389.24, 1.104, None),
        (67.8567, 4.1212, (1.90007, 31.6)),
        (-196.54, d8, None),
        (24.3989, 5.7566, (1.67731, 51.2)),
        (-80.5765, 7.0397, None),  # 10
        (INF, 2.0, None),  # 11: stop
        (51.8517, 0.8, (1.90534, 28.5)),
        (9.903, 4.4765, (1.55032, 75.5)),
        (48.1254, 3.8768, None),
        (35.0593, 3.8425, (1.5225, 62.2)),  # 15
        (-22.7102, d16, None),
        (80.324, 3.9661, (1.94595, 18)),
        (-29.7449, 0.8, (1.91197, 29)),
        (25.9338, d19, None),
        (93.1399, 6.4519, (1.51742, 52.1)),  # 20
        (-20.0027, 0.5733, None),
        (-20.9185, 1.2, (2.001, 29.1)),
        (-48.4755, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12085700B2/example-4")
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

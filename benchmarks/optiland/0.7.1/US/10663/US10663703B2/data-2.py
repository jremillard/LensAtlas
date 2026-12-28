"""US10663703B2/data-2: zoom lens, 19 elements, 28.91 to 67.89 mm, f/2.05 to 2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d33
    1: (28.91, 2.05, 36.81, 3.86, 14.92, 5.66, 19.57),
    2: (42.97, 2.05, 26.72, 16.61, 8.44, 2.61, 25.9),
    3: (67.89, 2.06, 17.68, 29.64, 2.27, 0.95, 33.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 4.40628e-06, -2.80374e-09, 3.12113e-12, 2.43107e-15, -2.17038e-18),
    13: (0.0, -2.3614e-06, -1.08356e-09, -1.99552e-11, 1.00829e-13, -1.77388e-16),
    18: (0.0, 2.15576e-06, -2.33619e-09, -1.8204e-12, -1.99976e-16, 4.53234e-18),
    29: (0.0, -4.82313e-05, 1.54634e-08, 3.00393e-10, -1.04531e-12, 1.51938e-15),
    30: (0.0, -2.82244e-05, 5.87972e-08, 2.35247e-10, -8.07024e-13, 9.5668e-16),
}  # fmt: skip


def rows(d5, d13, d21, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (149.047, 2.1, (1.8081, 22.8)),  # 1
        (68.781, 8.93, (1.72916, 54.7)),
        (223.676, 0.15, None),
        (58.98, 8.28, (1.7725, 49.6)),
        (159.657, d5, None),  # 5
        (176.499, 1.5, (1.76902, 49.3)),
        (20.208, 9.19, None),
        (-63.499, 0.9, (1.76385, 48.5)),
        (24.792, 8.37, (1.85478, 24.8)),
        (-55.595, 1.57, None),  # 10
        (-41.903, 5.18, (1.48749, 70.2)),
        (-19.594, 1.2, (1.883, 40.8)),
        (-74.922, d13, None),
        (INF, 0.3, None),  # 14: stop
        (64.431, 4.46, (1.72916, 54.7)),  # 15
        (INF, 0.15, None),
        (40.646, 8.99, (1.804, 46.6)),
        (-88.16, 4.14, None),
        (-47.78, 1.5, (1.738, 32.3)),
        (25.016, 7.71, (1.497, 81.5)),  # 20
        (248.46, d21, None),
        (33.078, 6.71, (1.43875, 94.7)),
        (-469.348, 0.15, None),
        (40.254, 6.46, (1.59522, 67.7)),
        (-101.746, 0.3, None),  # 25
        (59.526, 4.51, (1.497, 81.5)),
        (-177.956, 1.0, (1.8061, 33.3)),
        (44.079, 4.23, None),
        (-1000.0, 3.0, (1.854, 40.4)),
        (109.178, 3.26, None),  # 30
        (-45.198, 1.2, (1.48749, 70.2)),
        (45.131, 6.42, (2.001, 29.1)),
        (-169.151, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10663703B2/data-2")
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

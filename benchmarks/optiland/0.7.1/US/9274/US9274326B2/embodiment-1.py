"""US9274326B2/embodiment-1: zoom lens, 9 elements, 2.85 to 13.159 mm, f/3.03 to 7.18. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d14, d16, d20
    1: (2.85, 3.03406, 45.0, 9.9567, 3.0353, 1.386, 0.556023),
    2: (5.9056, 4.49182, None, 4.4226, 2.646, 5.5587, 0.534796),
    3: (13.1588, 7.17697, None, 0.5, 4.65, 10.0714, 0.465198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -7.86733e-04, 7.82599e-06, -1.84746e-06, 5.79516e-08, -1.03121e-09, 0.0),
    4: (0.0, -4.94021e-04, 5.31701e-05, -2.00273e-06, 3.38548e-08, -3.13398e-10, 0.0),
    5: (0.0, 1.27038e-04, 1.48811e-04, 6.14678e-06, -9.91045e-07, 2.57315e-08, -2.43944e-10),
    6: (0.0, -1.08448e-03, 1.82487e-04, -1.15643e-05, 2.21533e-08, 2.58121e-08, -6.0063e-10),
    7: (0.0, -1.23095e-03, 2.16235e-04, -3.597e-05, 3.2691e-06, -1.4741e-07, 3.13837e-09),
    9: (2.25834, -4.34026e-03, -9.18776e-04, 1.48894e-04, -4.11546e-05, 0.0, 0.0),
    10: (0.0, 1.76847e-03, -1.68468e-04, 5.83587e-05, -5.32039e-06, 0.0, 0.0),
    15: (0.0, -6.45503e-03, 8.85654e-04, -9.70663e-05, 6.6558e-06, 0.0, 0.0),
    16: (0.0, -5.73196e-03, 8.40853e-04, -9.10932e-05, 5.19715e-06, 0.0, 0.0),
    17: (0.0, 7.12216e-03, -7.52511e-04, 4.63397e-05, -9.81215e-07, 0.0, 0.0),
    18: (0.0, 1.44194e-02, -1.53053e-03, 8.93429e-05, -1.84212e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (24.9517, 0.3, (1.883, 40.8)),  # 1
        (5.9712, 0.1979, (1.51358, 51.6)),
        (5.387, 3.5604, None),
        (59.29, 0.3, (1.8047, 41)),
        (7.0137, 0.7508, None),  # 5
        (6.675, 1.4908, (2.102, 16.8)),
        (9.9107, d7, None),
        (INF, -0.2, None),  # 8: stop
        (4.2653, 1.1231, (1.51845, 70)),
        (-17.0783, 1.1792, None),  # 10
        (6.027, 0.3, (2.00272, 19.3)),
        (3.9069, 0.5039, None),
        (11.8362, 1.4139, (1.497, 81.6)),
        (-5.9621, d14, None),
        (-29.0076, 0.3, (1.51845, 70)),  # 15
        (8.0208, d16, None),
        (-14.9638, 1.0017, (1.6355, 23.9)),
        (-5.9848, 0.31, None),
        (INF, 0.6, (1.5168, 64.2)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274326B2/embodiment-1")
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

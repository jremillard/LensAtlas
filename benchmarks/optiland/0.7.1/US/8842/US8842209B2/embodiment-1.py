"""US8842209B2/embodiment-1: zoom lens, 14 elements, 12.421 to 96.499 mm, f/4.15 to 5.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d10, d13, d20, d23, d25
    1: (12.4205, 4.1501, 42.2965, 0.7, 25.9181, 15.2606, 1.6, 4.3543, 17.965095),
    2: (34.6206, 5.09854, None, 14.3566, 12.2616, 5.6812, 4.2861, 11.2475, 18.052751),
    3: (96.4995, 5.80121, None, 25.6118, 1.0, 0.7, 9.376, 11.1452, 17.935606),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.19054e-06, -2.57541e-10, -4.29119e-13, 7.51529e-16),
    4: (0.0, 2.64437e-05, -9.93943e-08, 4.24958e-10, -1.05309e-12),
    14: (0.0, -5.97262e-05, -8.51313e-08, -2.68017e-09, 8.10554e-12),
    15: (0.0, 9.63105e-06, 8.41305e-07, -9.97338e-09, 5.51882e-11),
    19: (0.0, -1.05096e-04, 5.66408e-09, 2.63329e-08, -3.91149e-13),
    20: (0.0, -3.34994e-05, -1.10627e-07, 2.33207e-08, 1.24605e-10),
    23: (0.0, 3.28246e-05, 2.04303e-07, -1.89756e-08, 2.73388e-10),
    24: (0.0, -9.43777e-06, -1.24057e-07, 8.68159e-09, -6.86225e-11),
    25: (0.0, -2.64187e-05, -4.06586e-07, 1.17456e-08, -8.00712e-11),
}  # fmt: skip


def rows(d3, d10, d13, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (37.9845, 1.5, (1.94595, 18)),  # 1
        (29.3475, 7.5176, (1.772, 50)),
        (432.8037, d3, None),
        (-201.2953, 0.1, (1.51358, 51.6)),
        (2129.9105, 1.0, (1.91082, 35.2)),  # 5
        (11.9214, 5.5003, None),
        (-40.8276, 0.6, (1.883, 40.8)),
        (44.1484, 0.2, None),
        (28.0636, 2.5734, (1.95906, 17.5)),
        (-422.15, d10, None),  # 10
        (INF, 1.0, None),  # 11: stop
        (91.1468, 0.8844, (1.92286, 20.9)),
        (563.0983, d13, None),
        (11.6068, 5.2945, (1.51845, 70)),
        (-30.9772, 0.2, None),  # 15
        (33.2748, 2.25, (1.5168, 64.2)),
        (-65.212, 0.55, (2.001, 29.1)),
        (13.5166, 1.3, None),
        (16.5144, 3.7212, (1.58913, 61.3)),
        (-25.6409, d20, None),  # 20
        (-1172.6529, 2.5649, (1.92286, 20.9)),
        (-16.3785, 0.8, (1.88202, 37.2)),
        (17.3715, d23, None),
        (96.7798, 2.6104, (1.51845, 70)),
        (-49.7721, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8842209B2/embodiment-1")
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

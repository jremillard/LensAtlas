"""US8149514B2/table-42: zoom lens, 7 elements, 5.786 to 26.8 mm, f/3.03 to 6.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d17
    1: (5.7864, 3.02921, 35.3303, 14.1463, 2.636, 4.2965, 0.401608),
    2: (11.4767, 4.55167, None, 5.2646, 8.5161, 4.0154, 0.346581),
    3: (26.7998, 6.53395, None, 0.2, 23.1569, 2.6861, 0.399819),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.45141, 7.96134e-04, 4.37615e-06, -3.49951e-06, 2.82588e-07, -9.66903e-09, 1.1904e-10),
    3: (0.0, 1.49295e-04, 1.49208e-06, -2.19105e-06, 1.69875e-07, -5.56163e-09, 6.49477e-11),
    5: (0.0, -8.65393e-04, -1.02618e-05, -2.85667e-07, -1.61372e-07, 3.2973e-08, -1.69534e-09),
    12: (0.0, 6.56179e-04, -9.84731e-08, -1.07336e-06, 1.54031e-07, -4.49727e-09, 0.0),
    13: (0.0, 8.30977e-04, -9.79112e-06, 1.21591e-06, 1.19379e-08, -1.54444e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (105.8804, 1.06, (1.8528, 39)),  # 1
        (6.23376, 1.504, None),
        (8.46665, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (6.1523, 1.8816, (1.68863, 52.8)),  # 5
        (-32.24219, 0.1, None),
        (8.16407, 1.4133, (1.83481, 42.7)),
        (-7.68828, 0.01, (1.56732, 42.8)),
        (-7.68828, 0.4, (1.71736, 29.5)),
        (3.50287, 0.985, None),  # 10
        (INF, d11, None),  # 11: stop
        (-35.85802, 1.334, (1.68863, 52.8)),
        (-10.1698, d13, None),
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8149514B2/table-42")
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

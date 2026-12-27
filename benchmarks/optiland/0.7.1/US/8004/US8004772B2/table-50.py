"""US8004772B2/table-50: zoom lens, 6 elements, 5.293 to 24.012 mm, f/3.04 to 6.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (5.2926, 3.04251, 36.5361, 14.0464, 2.636, 4.7387, 0.42603),
    2: (11.4781, 4.88869, None, 5.0701, 11.1355, 3.1363, 0.352445),
    3: (24.012, 6.20669, None, 0.2, 23.4767, 2.6861, 0.388675),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.34333, 8.43676e-04, 3.592e-06, -3.29172e-06, 2.85355e-07, -9.76033e-09, 1.18324e-10),
    3: (0.0, 1.80977e-04, 4.80208e-06, -2.19007e-06, 1.70661e-07, -5.4978e-09, 6.36027e-11),
    5: (-0.227637, -3.76705e-04, 2.78981e-05, -8.69457e-06, 6.43727e-07, 0.0, 0.0),
    11: (0.0, -1.52329e-04, -2.60128e-06, -7.83396e-07, 1.95923e-07, -3.84055e-09, 0.0),
    12: (0.0, 3.23671e-05, -1.87291e-05, 1.47652e-06, 3.09913e-08, 7.47159e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (42.52694, 1.06, (1.8528, 39)),  # 1
        (5.68093, 1.504, None),
        (8.67288, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.36525, 2.5, (1.80359, 40.8)),  # 5
        (-71.54269, 0.4, (1.80518, 25.5)),
        (3.82048, 0.4769, None),
        (17.07332, 1.1441, (1.7725, 49.6)),
        (-16.77307, 0.3, None),
        (INF, d10, None),  # 10: stop
        (-80.54801, 1.334, (1.68863, 52.8)),
        (-11.93863, d12, None),
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-50")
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

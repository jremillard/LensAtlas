"""US8203799B2/example-16: zoom lens, 9 elements, 6.22 to 18.595 mm, f/3.12 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16
    1: (6.21961, 3.116, 35.0, 11.4437, 4.52788, 2.18372),
    2: (10.7392, 4.3832, 19.6, 5.81199, 5.67324, 6.6656),
    3: (18.59456, 5.9, 11.3, 0.3, 15.58729, 2.27378),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.4957e-04, 5.9841e-06, 4.4992e-07),
    6: (0.0, -1.2452e-04, 0.0, 0.0),
    8: (-1.2598, -1.1437e-03, 1.8648e-05, 4.954e-07),
    9: (-1.8866, 2.3465e-04, 3.5155e-06, 1.0995e-07),
    10: (-1.0, 1.757e-04, -2.5719e-06, 3.2121e-07),
    17: (0.0, -9.1445e-05, -1.4656e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (41.8026, 0.8, (1.7725, 49.6)),  # 1
        (9.2873, 1.8, None),
        (INF, 7.0, (1.90366, 31.31)),
        (INF, 0.3, None),
        (27.6354, 0.7, (1.53071, 55.69)),  # 5
        (24.5525, 0.35, (1.7629, 15.8)),
        (178.1062, 0.6, (1.53071, 55.69)),
        (13.8043, d8, None),
        (7.307, 1.8, (1.8061, 40.92)),
        (-22.2795, 0.1, None),  # 10
        (INF, 0.2, None),  # 11: stop
        (6.8649, 1.2, (1.741, 52.64)),
        (-73.943, 0.4, (1.84666, 23.78)),
        (4.1446, d14, None),
        (-311.5513, 0.6, (1.58313, 59.38)),  # 15
        (12.1293, d16, None),
        (11.3795, 2.0, (1.8061, 40.92)),
        (-29.3636, 2.9706, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.38967, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-16")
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

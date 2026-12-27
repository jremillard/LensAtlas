"""US7742235B2/table-13: zoom lens, 6 elements, 4.457 to 15.599 mm, f/2.89 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.4571, 2.88754, 39.966, 12.9157, 2.7747, 4.3294),
    2: (8.7833, 3.98155, None, 4.8287, 8.8214, 3.951),
    3: (15.5991, 5.77047, None, 1.356, 17.8788, 2.9048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.19386, 8.96521e-04, 4.59764e-06, -8.07084e-07, 3.88915e-08, -8.10532e-10, 1.45996e-11),
    3: (0.0, 1.02754e-04, 6.90901e-07, -9.90679e-07, 6.89435e-08, -2.14111e-09, 2.99375e-11),
    6: (-0.211148, -3.27702e-04, 2.43383e-05, -9.53606e-06, 1.06365e-06, 0.0, 0.0),
    11: (0.0, -8.31179e-04, 1.37132e-05, -1.86462e-06, 0.0, 0.0, 0.0),
    12: (0.0, -5.84551e-04, 3.54458e-06, -1.11944e-06, -1.83083e-08, 5.93006e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (19.24418, 1.0, (2.0114, 39.5)),  # 1
        (4.86597, 1.7791, None),
        (8.40003, 1.6, (2.14, 17)),
        (13.11235, d4, None),
        (INF, 0.35, None),  # 5: stop
        (4.76772, 2.5, (1.80359, 40.8)),
        (-12.3233, 0.4, (1.80518, 25.5)),
        (4.28005, 0.4769, None),
        (15.25254, 1.1441, (1.7725, 49.6)),
        (-15.25254, d10, None),  # 10
        (34.991, 1.52, (1.66547, 55.2)),
        (-18.93338, d12, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, 0.0, None),
        (INF, 0.89301, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7742235B2/table-13")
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

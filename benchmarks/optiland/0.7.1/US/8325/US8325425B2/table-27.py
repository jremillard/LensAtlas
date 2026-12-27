"""US8325425B2/table-27: zoom lens, 8 elements, 6.119 to 39.952 mm, f/3.12 to 5.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.1187, 3.12003, 34.8394, 0.6, 15.729, 2.2919, 5.3284, 0.501071),
    2: (12.9818, 3.77592, None, 4.1205, 4.5669, 3.2444, 7.8978, 0.537118),
    3: (39.9518, 5.46453, None, 15.515, 1.0, 15.6615, 1.7755, 0.50593),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 7.16481e-05, -9.20654e-07, 9.31422e-09, -1.08989e-11),
    5: (-1.96424, 1.20304e-03, -7.06323e-06, 1.22887e-07, 1.45469e-09),
    9: (-0.449892, 1.71358e-04, 2.95164e-05, -5.81944e-06, 6.34879e-07),
    14: (0.0, 3.68685e-05, 7.2426e-06, -3.15541e-07, 5.13901e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (20.56187, 0.8, (1.92286, 20.9)),  # 1
        (14.8127, 3.2, (1.72916, 54.7)),
        (158.733, d3, None),
        (-59.17839, 1.1, (1.85976, 40.6)),
        (5.51137, 1.1316, None),  # 5
        (7.62681, 1.7, (1.94595, 18)),
        (14.57504, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.20287, 2.5, (1.85135, 40.1)),
        (9.49076, 0.4, (1.92286, 20.9)),  # 10
        (3.47256, 0.5, None),
        (9.45232, 1.5, (1.7725, 49.6)),
        (-630.0797, d13, None),
        (12.45881, 1.8, (1.62299, 58.1)),
        (-53.07139, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325425B2/table-27")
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

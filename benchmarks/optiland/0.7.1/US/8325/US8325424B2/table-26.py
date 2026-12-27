"""US8325424B2/table-26: zoom lens, 7 elements, 5.168 to 24.335 mm, f/3.27 to 6.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d2, d6, d12, d14, d16
    1: (5.1685, 3.2682, 38.1988, 0.6, 17.4325, 2.4468, 5.6931, 0.509969),
    2: (11.22, 4.15816, None, 8.7177, 7.1763, 7.1761, 5.2289, 0.484622),
    3: (24.3347, 6.23804, None, 12.8658, 1.3, 17.7813, 2.3842, 0.500358),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.3448e-04, -9.96145e-07, 0.0, 0.0),
    4: (-3.3615, 2.01372e-03, -3.87027e-05, 1.15749e-06, -1.4679e-08),
    8: (-0.295367, -2.26495e-04, 2.36597e-05, -8.11256e-06, 8.89822e-07),
    13: (0.0, 3.02355e-05, 2.23022e-06, -5.36111e-08, 0.0),
}  # fmt: skip


def rows(d2, d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (31.86466, 2.5, (1.72916, 54.7)),  # 1
        (134.8414, d2, None),
        (-248.2668, 1.2, (1.85976, 40.6)),
        (5.75364, 1.94, None),
        (8.39253, 1.7, (1.94595, 18)),  # 5
        (14.57504, d6, None),
        (INF, 0.0, None),  # 7: stop
        (4.61391, 2.5, (1.77377, 47.2)),
        (-92.73069, 0.4, (1.80518, 25.5)),
        (4.14814, 0.5, None),  # 10
        (16.8312, 1.8, (1.72916, 54.7)),
        (-14.51842, d12, None),
        (165.0859, 1.8, (2.0017, 20.6)),
        (-32.87752, d14, None),
        (INF, 1.0, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325424B2/table-26")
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

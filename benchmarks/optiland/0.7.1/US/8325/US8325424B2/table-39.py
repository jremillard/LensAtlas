"""US8325424B2/table-39: zoom lens, 8 elements, 5.145 to 24.258 mm, f/3.4 to 6.21. Optiland 0.7.1.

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
    1: (5.1453, 3.39777, 39.6513, 0.5, 14.541, 1.8762, 5.7217, 0.506958),
    2: (11.1795, 4.28927, None, 6.6971, 5.6054, 5.9504, 5.8647, 0.482431),
    3: (24.2583, 6.21311, None, 12.277, 1.45, 15.455, 2.4832, 0.495241),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.36523e-05, 9.09025e-08, -2.14561e-09, 1.60945e-11),
    4: (0.0, 2.88191e-04, -4.57427e-06, 4.34209e-08, -2.20674e-10),
    5: (-3.39371, 2.17647e-03, -4.18815e-05, 9.46075e-07, -1.34979e-08),
    9: (-0.288099, -2.3838e-04, -5.03439e-06, 6.9251e-07, 2.49143e-07),
    14: (0.0, -3.29945e-05, 1.29659e-05, -6.41813e-07, 1.26725e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (97.05992, 0.7, (2.14422, 17.5)),  # 1
        (46.46025, 2.5, (1.883, 40.8)),
        (-47.7771, d3, None),
        (-22.51907, 0.9, (1.85976, 40.6)),
        (5.49697, 0.9678, None),  # 5
        (7.89898, 1.7, (2.0017, 20.6)),
        (21.79417, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.55112, 2.5, (1.85976, 40.6)),
        (21.65382, 0.4, (2.0017, 20.6)),  # 10
        (4.17957, 0.6, None),
        (22.76037, 1.5, (1.883, 40.8)),
        (-13.1901, d13, None),
        (-136.7389, 1.8, (1.8042, 46.5)),
        (-15.86951, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325424B2/table-39")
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

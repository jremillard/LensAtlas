"""US8432618B2/embodiment-6: zoom lens, 11 elements, 4.752 to 82.796 mm, f/2.92 to 4.73. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7524, 2.92211, 38.7987, 0.6, 28.3436, 5.6902, 5.6395, 0.930947),
    2: (30.0086, 3.79007, None, 21.504, 4.4919, 6.6609, 13.4015, 0.910535),
    3: (82.7959, 4.7272, None, 29.6351, 2.1, 20.9512, 3.3997, 0.910767),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.89832e-05, -3.03781e-07, -5.85454e-09, 3.96602e-11),
    7: (0.0, 5.79983e-05, -1.94402e-06, 2.07079e-07, -4.5243e-09),
    15: (0.0, -5.26852e-04, -1.26992e-05, -6.9098e-07, 4.33611e-09),
    18: (0.0, -9.06513e-06, 1.64133e-06, -2.22798e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (55.65528, 1.15, (1.84666, 23.8)),  # 1
        (33.98422, 5.331, (1.497, 81.6)),
        (-415.8793, 0.15, None),
        (29.08477, 3.4, (1.72916, 54.7)),
        (70.97887, d5, None),  # 5
        (191.1603, 1.4, (1.8047, 41)),
        (7.39397, 4.0, None),
        (-31.80553, 0.8, (1.7725, 49.6)),
        (14.06302, 0.8557, None),
        (14.7353, 2.1, (1.92286, 20.9)),  # 10
        (284.213, d11, None),
        (INF, 1.2, None),  # 12: stop
        (6.37055, 2.0, (1.497, 81.6)),
        (95.78405, 2.6, None),
        (13.84957, 1.7, (1.85135, 40.1)),  # 15
        (-10.30116, 0.45, (1.90366, 31.3)),
        (9.5805, d17, None),
        (16.54933, 2.9, (1.60602, 57.4)),
        (-12.79538, 0.55, (1.68893, 31.2)),
        (-54.32977, d20, None),  # 20
        (INF, 0.9, (1.51633, 64)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8432618B2/embodiment-6")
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

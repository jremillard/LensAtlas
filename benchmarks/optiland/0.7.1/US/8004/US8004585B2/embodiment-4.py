"""US8004585B2/embodiment-4: zoom lens, 15 elements, 14.4 to 43.693 mm, f/3.63 to 5.67. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d25
    1: (14.4002, 3.62531, 40.4543, 0.54, 3.1685, 11.3296, 15.070026),
    2: (25.083, 4.79832, None, 4.3311, 2.6924, 4.4773, 26.581975),
    3: (43.6932, 5.66523, None, 20.6494, 3.7256, 1.6, 32.150295),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-1.0, -4.64962e-05, -1.26354e-07, 7.29053e-09, -1.62407e-10),
}  # fmt: skip


def rows(d4, d10, d12, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (41.5872, 1.2, (1.84666, 23.8)),  # 1
        (24.9841, 0.01, (1.56732, 42.8)),
        (24.9841, 7.2796, (1.8042, 46.5)),
        (148.9323, d4, None),
        (44.2338, 0.7, (1.90366, 31.3)),  # 5
        (9.2005, 4.9448, None),
        (-35.0315, 0.7, (1.8042, 46.5)),
        (22.981, 0.1843, None),
        (17.0296, 3.4151, (1.92286, 20.9)),
        (-37.7114, d10, None),  # 10
        (-20.2523, 0.7, (1.82386, 32)),
        (-105.3017, d12, None),
        (-196.545, 1.4454, (1.8042, 46.5)),
        (-38.6081, 1.1, None),
        (18.4086, 2.9349, (1.744, 44.9)),  # 15
        (-14.2272, 0.01, (1.56732, 42.8)),
        (-14.2272, 0.8138, (1.84666, 23.8)),
        (-161.4567, 1.1, None),
        (INF, 13.8974, None),  # 19: stop
        (33.3753, 3.5648, (1.51443, 63.3)),  # 20
        (-10.1443, 0.01, (1.56732, 42.8)),
        (-10.1443, 0.7, (1.8061, 33.3)),
        (75.4774, 0.5091, None),
        (27.5134, 2.3752, (1.84666, 23.8)),
        (-500.0, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-4")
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

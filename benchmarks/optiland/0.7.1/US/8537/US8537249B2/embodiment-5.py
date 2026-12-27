"""US8537249B2/embodiment-5: zoom lens, 13 elements, 14.42 to 67.899 mm, f/3.61 to 5.77. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23
    1: (14.4199, 3.60542, 39.8151, 1.0, 29.6858, 3.1, 6.4729, 14.948841),
    2: (31.2913, 5.15047, None, 8.8472, 14.1186, 5.2584, 12.0343, 14.948332),
    3: (67.8994, 5.76893, None, 17.2942, 2.1051, 9.0148, 11.8445, 14.947105),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 1.57114e-06, 0.0),
    16: (0.0, 1.51261e-04, 0.0),
    17: (0.0, -2.17837e-05, -9.6396e-08),
    23: (0.0, -2.17009e-05, -1.16487e-07),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (34.0068, 1.3, (1.84666, 23.8)),  # 1
        (22.4545, 8.3279, (1.72916, 54.7)),
        (422.6024, 0.1, (1.5134, 52.9)),
        (574.5095, d4, None),
        (251.1281, 1.15, (1.91082, 35.2)),  # 5
        (11.8057, 5.4454, None),
        (-32.2852, 0.85, (1.6968, 55.5)),
        (46.2317, 0.15, None),
        (24.3468, 2.2815, (1.94595, 18)),
        (105.6552, d10, None),  # 10
        (INF, 1.5, None),  # 11: stop
        (10.4712, 2.3556, (1.71736, 29.5)),
        (15.585, 0.15, None),
        (11.7432, 0.5, (1.90366, 31.3)),
        (6.8802, 4.4538, (1.5067, 70.5)),  # 15
        (105.0608, 2.2021, None),
        (33.319, 2.9128, (1.587, 59.6)),
        (-10.9359, 0.5, (1.8061, 33.3)),
        (-18.9309, d19, None),
        (920.6327, 0.6, (1.8045, 39.6)),  # 20
        (11.7856, d21, None),
        (54.1873, 4.0122, (1.5067, 70.5)),
        (-40.5581, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537249B2/embodiment-5")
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

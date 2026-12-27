"""US8934177B2/embodiment-6: zoom lens, 13 elements, 14.42 to 67.901 mm, f/3.61 to 5.77. Optiland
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
    1: (14.42, 3.60557, 39.6323, 1.0021, 29.6067, 3.1, 6.7022, 15.860854),
    2: (31.2903, 5.15055, None, 8.9196, 14.2141, 5.5162, 11.7609, 15.86097),
    3: (67.9014, 5.76932, None, 16.8303, 2.1493, 10.2222, 11.2093, 15.860288),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 1.411e-06, 0.0),
    16: (0.0, 1.66788e-04, 0.0),
    17: (0.0, -2.11534e-05, -1.76564e-07),
    23: (0.0, -3.23969e-05, -1.60747e-07),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (33.9582, 1.3, (1.84666, 23.8)),  # 1
        (22.4962, 8.7237, (1.72916, 54.7)),
        (363.4877, 0.1742, (1.5134, 52.9)),
        (672.0602, d4, None),
        (309.5152, 1.15, (1.91082, 35.2)),  # 5
        (11.7952, 5.3791, None),
        (-38.8612, 0.85, (1.6968, 55.5)),
        (37.1355, 0.15, None),
        (21.5901, 2.412, (1.94595, 18)),
        (74.5386, d10, None),  # 10
        (INF, 1.5, None),  # 11: stop
        (10.0636, 2.5067, (1.71736, 29.5)),
        (11.6522, 0.15, None),
        (9.9583, 0.5, (1.90366, 31.3)),
        (6.5525, 3.5046, (1.5067, 70.5)),  # 15
        (79.6979, 2.2332, None),
        (40.3677, 2.638, (1.587, 59.6)),
        (-12.5075, 0.5, (1.8061, 33.3)),
        (-20.343, d19, None),
        (39.9896, 0.6, (1.8045, 39.6)),  # 20
        (11.1016, d21, None),
        (63.17, 3.4558, (1.5067, 70.5)),
        (-58.1445, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8934177B2/embodiment-6")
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

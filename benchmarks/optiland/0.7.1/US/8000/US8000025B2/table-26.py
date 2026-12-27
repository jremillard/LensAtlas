"""US8000025B2/table-26: zoom lens, 11 elements, 4.605 to 52.497 mm, f/3.42 to 5.64. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (4.6049, 3.42225, 40.901, 0.3, 18.1817, 5.7814, 2.5, 0.932147),
    2: (14.9993, 4.69287, None, 9.7009, 6.0382, 4.2306, 9.0943, 0.898624),
    3: (52.4971, 5.64395, None, 21.5121, 1.0, 12.6513, 5.2933, 0.900697),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 6.17753e-06, -1.49369e-09, -8.29862e-11, 4.82705e-13, 0.0),
    14: (-2.06747, -1.16941e-03, -2.34186e-04, -6.87246e-08, -2.18647e-06, 0.0),
    18: (0.0, -3.08123e-04, 6.64049e-05, -9.04968e-06, 6.32666e-07, -1.69826e-08),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (19.7446, 0.75, (1.80518, 25.5)),  # 1
        (14.4253, 0.01, (1.56732, 42.8)),
        (14.4253, 4.5806, (1.58842, 61.4)),
        (INF, d4, None),
        (51.4568, 0.4, (1.90366, 31.3)),  # 5
        (5.5627, 3.1272, None),
        (-25.0776, 0.4, (1.72916, 54.7)),
        (14.2715, 0.1666, None),
        (10.681, 1.5534, (1.94595, 18)),
        (75.9334, d10, None),  # 10
        (INF, 0.3, None),  # 11: stop
        (4.018, 2.4433, (1.48749, 70.4)),
        (-21.0943, 0.2, None),
        (6.142, 1.2353, (1.68398, 31.2)),
        (-42.7056, 0.01, (1.56732, 42.8)),  # 15
        (-42.7056, 0.4, (2.00069, 25.5)),
        (4.558, d17, None),
        (10.1212, 1.3166, (1.525, 70.3)),
        (21.5183, d19, None),
        (INF, 0.78, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8000025B2/table-26")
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

"""US9432586B2/embodiment-2: zoom lens, 9 elements, 14.49 to 40.537 mm, f/3.64 to 5.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4902, 3.64036, 39.9416, 21.2532, 1.7859, 8.7725, 14.204603),
    2: (24.2365, 5.20117, None, 8.4036, 4.6091, 13.7459, 14.196341),
    3: (40.5374, 5.82518, None, 0.8724, 8.2329, 22.7068, 14.213068),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -3.05232e-05, 6.20133e-06, -2.88868e-07, 6.0448e-09),
    8: (0.0, 1.49733e-05, 6.70981e-06, -3.36836e-07, 7.25149e-09),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (24.4892, 0.8, (1.8061, 33.3)),  # 1
        (11.3208, 4.7009, None),
        (-62.6101, 0.7, (1.5168, 64.2)),
        (19.2939, 1.0931, None),
        (16.486, 2.0305, (1.84666, 23.8)),  # 5
        (32.5387, d6, None),
        (13.4826, 1.981, (1.80755, 40.9)),
        (-106.7295, 1.0225, None),
        (INF, 2.1891, None),  # 9: stop
        (-24.0785, 0.5, (1.8061, 33.3)),  # 10
        (8.7313, 2.8539, (1.56384, 60.8)),
        (-14.3123, 1.0, None),
        (33.2664, 1.5, (1.71295, 55.3)),
        (-138.9858, d14, None),
        (-92.6771, 0.6, (1.6168, 39.5)),  # 15
        (14.064, d16, None),
        (59.1345, 3.572, (1.76411, 46.5)),
        (-49.6641, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9432586B2/embodiment-2")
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

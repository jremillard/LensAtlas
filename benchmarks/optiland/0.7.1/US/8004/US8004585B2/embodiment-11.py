"""US8004585B2/embodiment-11: zoom lens, 15 elements, 14.402 to 43.976 mm, f/3.61 to 5.62. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d25
    1: (14.4015, 3.60574, 40.4525, 1.1532, 3.4367, 14.1454, 17.566007),
    2: (25.165, 4.61537, None, 11.2057, 3.1363, 7.3388, 25.566552),
    3: (43.976, 5.61571, None, 22.2817, 3.8367, 2.6, 35.567755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (2.91946, -1.15818e-04, -3.30944e-07, -5.69984e-10, -9.08042e-11),
}  # fmt: skip


def rows(d4, d10, d12, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (54.6707, 1.2, (1.84666, 23.8)),  # 1
        (29.7364, 0.01, (1.56732, 42.8)),
        (29.7364, 5.6985, (1.8042, 46.5)),
        (366.8385, d4, None),
        (47.7619, 0.7, (1.883, 40.8)),  # 5
        (9.8064, 4.4227, None),
        (-66.6827, 0.7, (1.8042, 46.5)),
        (26.9971, 0.15, None),
        (16.9362, 3.0429, (1.84666, 23.8)),
        (-71.1062, d10, None),  # 10
        (-21.7062, 0.8, (1.8042, 46.5)),
        (-77.4844, d12, None),
        (INF, 0.8, None),  # 13: stop
        (-641.2228, 1.478, (1.8042, 46.5)),
        (-37.8506, 0.15, None),  # 15
        (15.4941, 2.7994, (1.7433, 49.2)),
        (-23.0858, 0.01, (1.56732, 42.8)),
        (-23.0858, 3.3007, (1.80518, 25.5)),
        (48.9539, 4.7537, None),
        (209.6631, 0.8, (1.5168, 64.2)),  # 20
        (35.6814, 5.0607, None),
        (16.9391, 5.6078, (1.51443, 63.3)),
        (-8.6384, 0.01, (1.56732, 42.8)),
        (-8.6384, 0.8, (1.7433, 49.2)),
        (-56.3988, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-11")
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

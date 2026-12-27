"""US8019211B2/example-2: zoom lens, 17 elements, 7.1 to 13.8 mm, f/3.6 to 4.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d10, d13, d14, d24, d29
    1: (7.1001, 3.60033, 59.1986, 20.339, 2.6476, 6.082, 2.0742, 15.271107),
    2: (9.7001, 3.97447, None, 10.3051, 3.1012, 4.893, 4.2594, 17.502237),
    3: (13.8002, 4.76205, None, 2.2445, 6.3193, 1.5, 10.2667, 18.070889),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 2.99685e-05, -3.78763e-08, 9.24137e-11, -1.31809e-14, 0.0, 0.0),
    8: (0.0, -1.756e-05, -3.3887e-07, 2.41772e-09, -5.36007e-11, 5.04722e-13, -2.0974e-15),
    11: (0.0, -2.19421e-06, -2.76971e-07, 6.79542e-09, 0.0, 0.0, 0.0),
    29: (0.0, 5.2009e-05, 4.94497e-07, -1.29592e-08, 1.895e-10, -9.82156e-13, 0.0),
}  # fmt: skip


def rows(d10, d13, d14, d24, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (32.4099, 2.0, (1.8042, 46.5)),  # 1
        (20.2507, 8.7233, None),
        (36.6752, 2.0, (1.8047, 41)),
        (17.6182, 3.9654, None),
        (26.4045, 1.0, (1.7725, 49.6)),  # 5
        (11.5604, 7.1305, None),
        (-173.5691, 1.5, (1.60602, 57.4)),
        (28.9319, 1.0776, None),
        (40.1429, 2.5166, (1.92286, 20.9)),
        (-795.0954, d10, None),  # 10
        (32.6975, 1.7655, (1.75026, 31.2)),
        (-33.1729, 0.7, (1.84666, 23.8)),
        (-2661.0584, d13, None),
        (INF, d14, None),  # 14: stop
        (19.6878, 2.9174, (1.59983, 61.5)),  # 15
        (-14.7332, 0.7, (1.82805, 29.5)),
        (10.8589, 3.6988, (1.84666, 23.8)),
        (-30.0907, 0.5603, None),
        (44.1314, 2.2771, (1.497, 81.6)),
        (-19.6508, 0.7, (1.81693, 33)),  # 20
        (11.9614, 4.2198, (1.497, 81.6)),
        (-29.4625, 0.2, None),
        (373.4861, 1.8289, (1.61293, 37)),
        (-60.4288, d24, None),
        (-19.481, 0.8, (1.70386, 29.3)),  # 25
        (-23.3084, 2.4745, (1.48749, 70.4)),
        (-14.251, 0.2, None),
        (-22.9914, 1.2, (1.8047, 41)),
        (-30.6682, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8019211B2/example-2")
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

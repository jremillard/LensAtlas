"""US10670848B2/table-9: zoom lens, 17 elements, 18.5 to 138 mm, f/3.43 to 5.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d15, d18, d24, d29
    1: (18.5, 3.43, 38.99, 1.5, 21.548, 7.138, 2.962, 10.431, 38.084237),
    2: (69.9, 5.19, None, 28.127, 6.77, 3.763, 6.338, 5.722, 73.943837),
    3: (138.0, 5.89, None, 41.786, 3.0, 2.0, 8.101, 5.0, 83.312501),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.2598, 1.2404e-05, -3.23075e-08, 7.25627e-11, -1.73701e-13),
    16: (-1.2264, -1.61628e-05, -4.70348e-09, -4.6453e-11, 0.0),
    22: (-0.3275, 5.63011e-06, 2.27657e-08, -2.38116e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d15, d18, d24, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (168.3247, 2.0, (1.84666, 23.78)),  # 1
        (63.5937, 8.546, (1.59319, 67.9)),
        (-343.9262, 0.1, None),
        (61.2261, 5.226, (1.816, 46.62)),
        (223.1789, d5, None),  # 5
        (222.2854, 0.15, (1.55389, 38.23)),
        (153.3735, 1.2, (1.7725, 49.61)),
        (12.7983, 5.804, None),
        (-34.0102, 1.0, (1.816, 46.62)),
        (60.7684, 0.5, None),  # 10
        (30.1743, 5.169, (1.84666, 23.78)),
        (-28.1317, 0.447, None),
        (-23.6928, 1.0, (1.883, 40.76)),
        (-1288.8278, d14, None),
        (INF, d15, None),  # 15: stop
        (25.5131, 5.026, (1.52144, 67)),
        (-31.6553, 1.0, (1.85026, 32.35)),
        (-55.3019, d18, None),
        (40.3899, 1.0, (2.00069, 25.45)),
        (25.8165, 5.4, (1.49782, 82.51)),  # 20
        (-29.3499, 2.5, None),
        (-73.6144, 1.4, (1.7725, 49.61)),
        (19.1936, 2.6, (1.84666, 23.78)),
        (33.2373, d24, None),
        (178.7403, 3.089, (1.65311, 47.08)),  # 25
        (-69.5056, 0.1, None),
        (48.3544, 7.163, (1.48749, 70.4)),
        (-18.2461, 1.3, (1.90265, 35.7)),
        (-44.2532, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10670848B2/table-9")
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

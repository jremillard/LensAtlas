"""US11079577B2/example-5: zoom lens, 14 elements, 22.7 to 67.9 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22, d24
    1: (22.7, 2.92, 45.62, 63.857, 2.202, 19.524, 8.007, 5.193, 16.188781),
    2: (50.0, 2.92, None, 10.035, 10.972, 10.852, 19.445, 10.974, 19.692758),
    3: (67.9, 2.92, None, 2.501, 22.702, 10.688, 19.346, 6.787, 24.206947),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 3.46899e-06, 3.81982e-09, -6.40834e-12, 1.09738e-14, -4.8216e-18),
    22: (0.0, 6.88818e-06, -6.09818e-10, 8.4466e-12, -2.63571e-14, 0.0),
    23: (0.0, 8.06346e-06, -8.60497e-09, 2.28581e-11, -5.12367e-14, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (217.2239, 2.9, (1.74389, 49.53)),  # 1
        (30.2414, 13.112, None),
        (1223.5572, 2.1, (1.59349, 67)),
        (35.8181, 6.436, (2.00069, 25.46)),
        (72.5839, d5, None),  # 5
        (128.9112, 7.447, (1.816, 46.59)),
        (-39.6982, 1.5, (1.85, 27.03)),
        (-142.9408, 1.0, None),
        (40.8283, 1.5, (1.80518, 25.45)),
        (25.0719, 10.948, (1.603, 65.44)),  # 10
        (-92.3055, d11, None),
        (INF, 2.486, None),  # 12: stop
        (-55.5201, 1.3, (1.90265, 35.72)),
        (121.6217, 1.19, None),
        (-124.4061, 1.3, (1.6727, 32.18)),  # 15
        (22.4038, 6.4, (1.80809, 22.74)),
        (-97.2368, d17, None),
        (62.1388, 6.9, (1.48749, 70.32)),
        (-23.2151, 1.3, (1.78472, 25.64)),
        (-50.9732, d20, None),  # 20
        (186.2633, 4.2, (1.58913, 61.15)),
        (-79.5614, d22, None),
        (-33.8149, 1.5, (1.58913, 61.15)),
        (-131.2649, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11079577B2/example-5")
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

"""US10203488B2/embodiment-2: zoom lens, 21 elements, 18.561 to 291.425 mm, f/3.58 to 5.81.
Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d29, d36
    1: (18.5606, 3.57565, 38.80191, 2.157, 33.3636, 3.4682, 11.8383, 38.847047),
    2: (104.6515, 5.62482, None, 53.01, 11.3036, 9.643, 2.6629, 73.579292),
    3: (291.42454, 5.81064, None, 76.2522, 2.0, 9.6246, 1.0, 86.647729),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.8822e-06, -2.2935e-11, -2.3528e-11, 9.2157e-14),
    24: (0.0, 4.3278e-06, 1.8846e-09, 0.0, 0.0),
    30: (0.0, -1.3617e-05, -3.5586e-10, 1.8308e-11, -1.8679e-13),
}  # fmt: skip


def rows(d5, d15, d23, d29, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (175.6056, 2.2, (1.834, 37.16)),  # 1
        (67.4302, 8.8, (1.49782, 82.52)),
        (-587.7848, 0.1, None),
        (72.271, 6.45, (1.59319, 67.87)),
        (1826.1388, d5, None),  # 5
        (84.7687, 0.1, (1.55389, 38.09)),
        (73.9375, 1.2, (1.834807, 42.72)),
        (17.1873, 6.95, None),
        (-36.9822, 1.0, (1.816, 46.62)),
        (77.9263, 0.15, None),  # 10
        (36.6346, 5.3, (1.784723, 25.68)),
        (-36.6346, 0.8, None),
        (-26.1991, 1.0, (1.816, 46.62)),
        (63.7396, 2.05, (1.80809, 22.79)),
        (-643.2706, d15, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (65.8365, 3.4, (1.59319, 67.87)),
        (-50.1546, 0.1, None),
        (65.6817, 2.45, (1.48749, 70.41)),
        (-154.9743, 0.1, None),  # 20
        (46.7333, 4.2, (1.48749, 70.41)),
        (-35.7833, 1.0, (1.80809, 22.79)),
        (-191.9318, d23, None),
        (-57.2966, 0.2, (1.55389, 38.09)),
        (-59.725, 0.9, (1.696797, 55.52)),  # 25
        (28.51, 2.15, (1.72825, 28.46)),
        (91.9976, 4.1402, None),
        (-32.8954, 1.0, (1.729157, 54.66)),
        (-144.3315, d29, None),
        (6427.1919, 4.65, (1.58913, 61.18)),  # 30
        (-27.3818, 0.1, None),
        (31.4776, 5.85, (1.48749, 70.41)),
        (-43.7539, 1.45, None),
        (-113.5897, 1.0, (1.882997, 40.76)),
        (20.3481, 5.3, (1.548141, 45.79)),  # 35
        (-709.1453, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10203488B2/embodiment-2")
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

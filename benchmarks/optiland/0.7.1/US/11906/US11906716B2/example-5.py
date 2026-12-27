"""US11906716B2/example-5: zoom lens, 17 elements, 24.7 to 67.9 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d25, d31, d33
    1: (24.7, 2.92, 42.58, 2.0, 19.908, 9.1, 3.162, 3.023, 13.559174),
    2: (50.0, 2.92, None, 21.443, 6.376, 3.184, 2.189, 10.499, 26.939483),
    3: (67.9, 2.92, None, 31.758, 2.0, 2.0, 2.0, 12.881, 34.834693),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.57412e-06, -5.71627e-09, 9.08385e-12, -4.74214e-15),
    15: (0.0, -5.9045e-06, 3.98445e-09, -4.2992e-11, 9.10161e-14),
    19: (0.0, -5.71112e-06, -6.1617e-10, 2.42198e-11, -5.7194e-14),
    25: (0.0, 2.37352e-06, -6.63258e-09, -2.39696e-11, 1.99908e-14),
    30: (0.0, -6.17314e-06, -3.26346e-08, 1.3262e-10, -6.33629e-13),
}  # fmt: skip


def rows(d5, d13, d18, d25, d31, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (10957.49, 2.5, (1.84666, 23.8)),  # 1
        (273.2507, 3.923, (1.59319, 67.9)),
        (-4164.8091, 0.2, None),
        (97.8909, 5.85, (1.816, 46.59)),
        (1686.5488, d5, None),  # 5
        (500.0, 2.0, (1.67798, 54.89)),
        (19.6217, 7.571, None),
        (-119.4257, 1.2, (1.59319, 67.9)),
        (74.2767, 0.211, None),
        (36.8572, 5.028, (1.85, 27.03)),  # 10
        (146.1931, 4.217, None),
        (-25.9063, 1.2, (1.603, 65.44)),
        (-48.322, d13, None),
        (INF, 1.5, None),  # 14: stop
        (31.8609, 3.346, (1.79504, 28.69)),  # 15
        (60.3817, 1.288, None),
        (65.3208, 3.503, (1.49782, 82.57)),
        (-22831.885, d18, None),
        (52.1943, 4.361, (1.82098, 42.5)),
        (-99.8775, 0.663, None),  # 20
        (-484.1811, 1.2, (1.85478, 24.8)),
        (19.0497, 8.079, (1.49782, 82.57)),
        (-86.9834, 3.675, None),
        (61.0249, 5.155, (1.80604, 40.74)),
        (-60.8291, d25, None),  # 25
        (-310.5249, 2.912, (1.94594, 17.98)),
        (-59.5174, 0.2, None),
        (-155.6589, 1.2, (1.7725, 49.62)),
        (30.4299, 6.88, None),
        (-54.7368, 1.3, (1.9515, 29.83)),  # 30
        (317.1233, d31, None),
        (72.152, 4.819, (1.83481, 42.73)),
        (-315.4491, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11906716B2/example-5")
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

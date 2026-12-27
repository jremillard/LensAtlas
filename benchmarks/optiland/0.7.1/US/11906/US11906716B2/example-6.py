"""US11906716B2/example-6: zoom lens, 18 elements, 24.8 to 67.9 mm, f/2.96 to 2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d25, d31, d33, d35
    1: (24.8, 2.96, 42.58, 2.0, 20.464, 9.842, 2.978, 2.915, 1.0, 13.130475),
    2: (50.0, 2.98, None, 22.083, 6.484, 3.32, 2.225, 10.198, 2.234, 25.931365),
    3: (67.9, 2.99, None, 33.118, 2.0, 2.0, 2.053, 13.2, 1.084, 34.755905),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.89442e-06, -5.03173e-09, 9.04508e-12, -5.83062e-15),
    15: (0.0, -5.12384e-06, 3.61548e-09, -3.66003e-11, 7.76731e-14),
    19: (0.0, -5.21485e-06, -8.93869e-10, 2.28848e-11, -5.3478e-14),
    25: (0.0, 3.4586e-06, -6.25344e-09, -1.3795e-11, 2.51017e-14),
    30: (0.0, -6.74203e-06, -2.4277e-08, 5.92492e-11, -3.49332e-13),
}  # fmt: skip


def rows(d5, d13, d18, d25, d31, d33, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (800.0, 2.5, (1.84666, 23.8)),  # 1
        (214.4014, 3.846, (1.59319, 67.9)),
        (1317.1215, 0.2, None),
        (112.4262, 5.452, (1.816, 46.59)),
        (6769.9563, d5, None),  # 5
        (500.0, 2.0, (1.67798, 54.89)),
        (20.1483, 7.488, None),
        (-122.7141, 1.2, (1.59319, 67.9)),
        (65.7886, 0.272, None),
        (36.9186, 6.199, (1.85, 27.03)),  # 10
        (167.8314, 4.151, None),
        (-26.0907, 1.2, (1.603, 65.44)),
        (-47.5468, d13, None),
        (INF, 1.5, None),  # 14: stop
        (34.4078, 3.172, (1.79504, 28.69)),  # 15
        (61.0992, 1.04, None),
        (57.2334, 3.808, (1.49782, 82.57)),
        (-5887.8063, d18, None),
        (56.4489, 4.2, (1.82098, 42.5)),
        (-110.1792, 0.505, None),  # 20
        (-291.5983, 1.2, (1.85478, 24.8)),
        (21.3003, 9.632, (1.49782, 82.57)),
        (-65.881, 3.027, None),
        (55.5374, 5.156, (1.80604, 40.74)),
        (-64.8934, d25, None),  # 25
        (-368.5041, 2.887, (1.94594, 17.98)),
        (-62.4504, 0.2, None),
        (-158.4306, 1.2, (1.7725, 49.62)),
        (31.1763, 6.06, None),
        (-91.4544, 1.3, (1.9515, 29.83)),  # 30
        (81.4249, d31, None),
        (57.0897, 2.149, (1.80518, 25.45)),
        (69.0085, d33, None),
        (73.7084, 4.702, (1.64, 60.19)),
        (-314.5384, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11906716B2/example-6")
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

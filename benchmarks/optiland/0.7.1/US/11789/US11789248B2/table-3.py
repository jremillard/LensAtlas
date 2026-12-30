"""Zoom lens, 18 elements, 12.391 to 48.5427 mm, f/4.097 to 4.0994. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, from F/10, not given, object distance, d2, d11, d27, d29, d33
    1: (1.2391, INF, 1.0, 36.0687, 1.5475, 9.0915, 12.5002),
    2: (2.99966, INF, 18.7257, 6.9759, 5.4714, 7.3312, 27.3088),
    3: (4.85421, INF, 38.5878, 1.3, 4.6132, 13.5389, 36.0084),
    4: (1.22424, 201.9483, 1.0, 36.0687, 2.3344, 8.3046, 12.5002),
    5: (2.8667, 196.3433, 18.7257, 6.9759, 8.5287, 4.2738, 27.3088),
    6: (4.47449, 168.108, 38.5878, 1.3, 10.5943, 7.5577, 36.0084),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 1.34853e-05, 2.50321e-08, 1.08908e-09, -9.76278e-12, 0.0),
    6: (0.0, -1.99148e-05, -1.11313e-07, 2.58898e-09, -2.62678e-11, 0.0),
    10: (0.0, 1.98525e-05, 7.19009e-08, 1.16057e-10, 1.75533e-12, 0.0),
    24: (0.0, 1.11784e-05, -2.95173e-07, 2.52631e-09, -2.46151e-11, 8.75845e-14),
    25: (0.0, 8.16179e-05, -1.88253e-07, 2.81057e-09, -1.84232e-11, 0.0),
    26: (0.0, -1.82918e-05, -1.21185e-07, 1.24164e-09, -7.41193e-12, 0.0),
}  # fmt: skip


def rows(d2, d11, d27, d29, d33):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (56.4125, 6.0693, 1.59282),  # 1
        (166.5846, d2, None),
        (84.369, 1.3, 1.883),
        (12.7689, 5.6656, None),
        (30.0107, 1.3, 1.6935),  # 5
        (15.0273, 3.8732, None),
        (86.8704, 0.8, 1.883),
        (21.836, 10.5159, 1.6727),
        (-21.8236, 0.2, None),
        (-20.1793, 1.0, 1.77377),  # 10
        (-36.4654, d11, None),
        (INF, 1.0, None),
        (35.2263, 2.2633, 1.92286),
        (62.3832, 0.2, None),
        (16.7084, 4.3134, 1.618),  # 15
        (98.651, 0.9912, None),
        (39.077, 0.8, 1.90366),
        (11.8702, 5.2808, 1.618),
        (-77.0307, 0.8, 1.883),
        (137.0835, 1.0663, None),  # 20
        (273.0431, 0.8, 1.8042),
        (32.0535, 2.0185, 1.883),
        (68.0309, 2.9136, None),
        (-21.2856, 0.8, 1.88202),
        (-121.9508, 0.2, None),  # 25
        (26.5838, 4.3812, 1.4971),
        (-16.9039, d27, None),
        (77.0646, 0.8, 1.92119),
        (31.45, d29, None),
        (44.952, 4.0904, 1.75211),  # 30
        (-49.3023, 0.4011, None),
        (-51.1314, 1.0, 1.883),
        (175.4727, d33, None),
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11789248B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=51.9472)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=25.8372)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=16.559)
out["ih_3"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_4"] = focus(lens)
epd, distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_5"] = focus(lens)
epd, distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))

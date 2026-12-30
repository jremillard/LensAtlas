"""Zoom lens, 21 elements, 36.0267 to 145.5296 mm, f/2.0604 to 2.9089. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17

POSITIONS = {  # entrance pupil diameter, from F/10, not given, object distance, d5, d16, d29, d32, d37
    1: (3.60259, INF, 1.0, 34.1032, 2.2957, 9.3997, 13.5),
    2: (7.49685, INF, 29.0327, 11.6612, 5.3936, 9.8819, 19.5839),
    3: (14.5519, INF, 59.7393, 1.3, 3.4962, 13.0383, 23.5011),
    4: (3.46037, 626.8162, 1.0, 34.1032, 3.1957, 8.4997, 13.5),
    5: (6.53114, 611.5614, 29.0327, 11.6612, 8.3197, 6.9558, 19.5839),
    6: (9.93386, 586.0399, 59.7393, 1.3, 11.9612, 4.5732, 23.5011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    26: (-4.7618, -1.12558e-05, -5.41558e-09, 2.44928e-11, 6.66569e-15, -8.0014e-17),
    28: (-2.2576, -4.43682e-06, -2.17277e-09, -1.47235e-11, 7.75635e-14, -1.53877e-16),
    29: (0.0, -1.98686e-06, 3.48149e-09, -1.33604e-11, 6.20532e-14, -1.57248e-16),
    36: (-0.5742, 3.8299e-06, 1.75904e-08, -4.02738e-10, 1.60174e-12, -2.66841e-15),
    37: (0.0, -6.60728e-06, -1.46925e-09, -2.17773e-10, 7.57891e-13, -1.17814e-15),
}  # fmt: skip


def rows(d5, d16, d29, d32, d37):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (192.4282, 1.5, 1.91082),  # 1
        (100.0065, 10.0532, 1.497),
        (-252.2417, 0.2, None),
        (71.5654, 6.565, 1.497),
        (192.2789, d5, None),  # 5
        (83.7631, 1.5, 1.8707),
        (28.8102, 8.6177, None),
        (520.2462, 4.1099, 1.80518),
        (-79.0552, 0.4606, None),
        (-180.0295, 1.2, 1.8707),  # 10
        (128.0584, 4.0554, None),
        (-37.245, 1.2, 1.59282),
        (46.6295, 5.0613, 1.91082),
        (-120.2559, 1.9148, None),
        (-42.1599, 1.2, 1.72916),  # 15
        (-83.997, d16, None),
        (INF, 1.2, None),
        (38.6389, 5.2507, 1.92286),
        (120.0, 0.15, None),
        (35.4374, 5.0901, 1.59282),  # 20
        (97.2289, 0.4, None),
        (96.5811, 1.3, 1.84666),
        (19.5924, 13.115, 1.618),
        (-28.9537, 1.3, 1.90366),
        (150.9663, 2.2521, None),  # 25
        (-112.3666, 1.5, 1.80625),
        (-14100.5277, 0.2067, None),
        (40.344, 7.2282, 1.77377),
        (-38.9138, d29, None),
        (105.0374, 3.0753, 1.92286),  # 30
        (-93.2811, 0.9, 1.801),
        (27.9385, d32, None),
        (55.5333, 1.2, 1.91082),
        (18.9288, 9.5794, 1.5927),
        (-48.7564, 6.1999, None),  # 35
        (-23.1657, 1.8, 1.6935),
        (-77.5216, d37, None),
        (INF, 2.5, 1.5168),
        (INF, 1.0, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12158567B2/table-1")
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
lens = build(table, epd=epd, angle=30.9716)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=15.372)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=8.0578)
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

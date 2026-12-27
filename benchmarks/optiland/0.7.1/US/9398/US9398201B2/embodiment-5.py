"""US9398201B2/embodiment-5: zoom lens, 18 elements, 14.56 to 211.201 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d28, d30, d32, d34
    1: (14.5601, 3.64048, 39.8202, 0.45, 31.076, 1.6, 7.169, 0.45, 17.784748),
    2: (55.4438, 4.99258, None, 28.5592, 7.601, 6.1696, 7.3746, 12.8088, 17.785748),
    3: (211.2007, 5.82476, None, 59.7883, 1.0, 1.5951, 13.8411, 24.5691, 17.787979),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 5.4642e-05, 1.05384e-07, -1.66369e-10, 1.85982e-12),
    24: (0.0, -3.00831e-05, 0.0, 0.0, 0.0),
    30: (0.0, -2.19909e-05, -1.24526e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d28, d30, d32, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (95.7133, 1.8, (1.72825, 28.3)),  # 1
        (60.3694, 6.3554, (1.437, 95.1)),
        (-345.3317, 0.2, None),
        (62.1027, 3.8432, (1.59282, 68.6)),
        (198.4293, d5, None),  # 5
        (51.1493, 1.0, (1.883, 40.8)),
        (14.4405, 6.5535, None),
        (-32.8964, 0.7, (1.8042, 46.5)),
        (76.0885, 0.2, None),
        (33.5834, 3.2267, (1.94595, 18)),  # 10
        (-61.9735, 1.3326, None),
        (-23.4006, 0.7, (1.90366, 31.3)),
        (-80.2244, d13, None),
        (INF, 1.5, None),  # 14: stop
        (15.2288, 1.3798, (1.92286, 20.9)),  # 15
        (20.9517, 0.8564, None),
        (56.7113, 0.8, (1.80998, 40.9)),
        (37.5542, 0.2, None),
        (18.0838, 3.361, (1.48749, 70.4)),
        (-38.7872, 0.2, None),  # 20
        (42.1823, 0.6, (1.80518, 25.5)),
        (11.1593, 2.0106, (1.48749, 70.4)),
        (19.2332, 1.7134, None),
        (22.5914, 4.0772, (1.525, 70.3)),
        (-15.1717, 0.6, (1.56732, 42.8)),  # 25
        (-34.6135, 1.5961, None),
        (-345.1213, 1.6609, (1.51823, 59)),
        (-25.1014, d28, None),
        (62.694, 0.7, (1.525, 70.3)),
        (12.4396, d30, None),  # 30
        (-14.2685, 0.7, (1.59282, 68.6)),
        (-26.4062, d32, None),
        (-103.2479, 2.6156, (1.69895, 30)),
        (-29.1787, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9398201B2/embodiment-5")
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

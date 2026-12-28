"""US11061212B2/embodiment-7: zoom lens, 29 elements, 20 to 160 mm, f/2.79 to 3.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d18, d27, d30
    1: (20.0, 2.79, 37.87, 0.68, 41.32, 9.4),
    2: (70.0, 2.79, 12.52, 33.23, 5.84, 12.33),
    3: (160.0, 3.59, 5.55, 44.34, 6.14, 0.93),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    8: (1.37427, 2.03315e-07, 7.81593e-13, -3.64353e-14, 6.96153e-17, -6.51269e-20, 2.94208e-23, -5.16095e-27),
    19: (3.39569, 1.7851e-06, -1.45592e-08, 7.74769e-11, -5.56554e-13, 2.52398e-15, -6.7883e-18, 8.32703e-21),
}  # fmt: skip


def rows(d18, d27, d30):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (1393.075, 3.2, (1.7725, 49.6)),  # 1
        (64.961, 23.37, None),
        (-185.603, 2.7, (1.48107, 80)),
        (342.873, 0.19, None),
        (103.302, 6.2, (1.92286, 20.9)),  # 5
        (174.073, 4.69, None),
        (283.76, 13.44, (1.60311, 60.6)),
        (-130.894, 0.19, None),
        (1018.057, 9.48, (1.497, 81.5)),
        (-117.312, 2.5, (1.8, 29.8)),  # 10
        (-888.28, 11.4, None),
        (156.369, 2.5, (1.738, 32.3)),
        (57.423, 18.56, (1.497, 81.5)),
        (-203.72, 0.2, None),
        (76.551, 10.9, (1.53775, 74.7)),  # 15
        (-1600.77, 0.2, None),
        (103.61, 5.84, (1.76385, 48.5)),
        (312.199, d18, None),
        (61.821, 1.2, (1.883, 40.8)),
        (17.619, 5.58, None),  # 20
        (-108.819, 3.98, (1.84666, 23.8)),
        (-23.79, 0.7, (1.7725, 49.6)),
        (-104.343, 2.24, None),
        (-25.043, 0.7, (1.72916, 54.7)),
        (149.048, 0.16, None),  # 25
        (52.478, 3.97, (1.65412, 39.7)),
        (-74.712, d27, None),
        (-33.563, 0.9, (1.6516, 58.5)),
        (118.11, 2.32, (1.8081, 22.8)),
        (-429.292, d30, None),  # 30
        (INF, 1.29, None),  # 31: stop
        (873.73, 4.44, (1.755, 52.3)),
        (-59.354, 0.2, None),
        (66.289, 5.11, (1.618, 63.3)),
        (-205.049, 0.2, None),  # 35
        (60.805, 5.36, (1.497, 81.5)),
        (-163.751, 1.2, (2.001, 29.1)),
        (205.794, 0.2, None),
        (40.982, 10.68, (1.51633, 64.1)),
        (-52.808, 1.1, (1.7725, 49.6)),  # 40
        (76.694, 20.29, None),
        (40.913, 5.11, (1.48749, 70.2)),
        (-48.216, 0.2, None),
        (25.592, 5.57, (1.48749, 70.2)),
        (-41.357, 1.0, (2.00069, 25.5)),  # 45
        (22.831, 2.83, None),
        (674.962, 7.07, (1.8081, 22.8)),
        (-14.602, 1.0, (1.883, 40.8)),
        (1119.205, 6.0, None),
        (33.313, 4.75, (1.48749, 70.2)),  # 50
        (-962.957, 37.79, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061212B2/embodiment-7")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

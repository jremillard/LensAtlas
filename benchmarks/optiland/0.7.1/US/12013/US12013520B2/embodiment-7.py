"""US12013520B2/embodiment-7: zoom lens, 33 elements, 5.81 to 168.1 mm, f/1.55 to 2.25. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 39

POSITIONS = {  # focal length, F-number, half field, d19, d28, d30, d38
    1: (5.81, 1.55, 43.43, 2.95, 173.99, 1.0, 2.0),
    2: (25.0, 1.55, 12.41, 63.83, 76.06, 15.52, 24.52),
    3: (168.1, 2.25, 1.87, 103.61, 2.02, 1.98, 72.32),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    20: (-53566300.0, 3.67787e-07, -1.35004e-07, 1.62996e-07, -1.67349e-08, 9.43493e-10, -2.59196e-11, -8.97493e-14, 2.70937e-14, -6.85497e-16, 5.67177e-18),
    30: (1.749, 2.70861e-07, 1.844e-07, 2.21425e-08, -2.11538e-09, 1.00607e-10, -1.40432e-12, -8.43963e-14, 4.6607e-15, -9.01929e-17, 6.32238e-19),
    37: (-9.11099, -2.7829e-07, -2.83199e-07, -1.58227e-08, 1.21937e-09, -6.03759e-11, -1.6688e-12, 3.1456e-13, -1.39946e-14, 2.77541e-16, -2.1391e-18),
}  # fmt: skip


def rows(d19, d28, d30, d38):
    """Surfaces 1 to 61: radius, thickness, (index, Abbe number)."""
    return [
        (234.626, 5.35, (1.801, 35)),  # 1
        (88.534, 55.04, None),
        (-191.846, 4.4, (1.72916, 54.7)),
        (595.682, 0.2, None),
        (225.384, 9.39, (1.89286, 20.4)),  # 5
        (505.347, 12.55, None),
        (-859.483, 15.49, (1.43387, 95.1)),
        (-176.929, 0.2, None),
        (-9039.97, 4.2, (1.7888, 28.4)),
        (273.512, 21.89, (1.43875, 94.7)),  # 10
        (-229.772, 23.84, None),
        (904.437, 14.16, (1.43387, 95.1)),
        (-303.209, 0.25, None),
        (206.976, 4.3, (1.7888, 28.4)),
        (138.379, 1.26, None),  # 15
        (145.548, 34.84, (1.497, 81.5)),
        (-234.17, 0.15, None),
        (150.143, 11.48, (1.76385, 48.5)),
        (337.584, d19, None),
        (-24323.77, 2.5, (1.7725, 49.6)),  # 20
        (56.798, 2.81, None),
        (78.585, 1.5, (1.6968, 55.5)),
        (50.827, 4.57, None),
        (189.763, 12.79, (1.7783, 23.9)),
        (-37.18, 1.5, (1.755, 52.3)),  # 25
        (108.287, 10.68, None),
        (-40.972, 1.5, (1.883, 40.8)),
        (-73.523, d28, None),
        (217.433, 9.7, (1.59522, 67.7)),
        (-123.383, d30, None),  # 30
        (67.757, 2.0, (1.85025, 30.1)),
        (60.387, 18.58, (1.43875, 94.7)),
        (-136.959, 0.2, None),
        (576.443, 1.9, (1.85478, 24.8)),
        (100.991, 6.71, (1.497, 81.5)),  # 35
        (551.364, 0.25, None),
        (173.732, 4.43, (1.60311, 60.6)),
        (-555.252, d38, None),
        (INF, 2.15, None),  # 39: stop
        (-85.784, 1.5, (1.755, 52.3)),  # 40
        (24.298, 5.38, (1.7783, 23.9)),
        (111.518, 7.93, None),
        (-29.722, 1.5, (1.804, 46.5)),
        (102.824, 21.57, (1.60342, 38)),
        (-42.615, 0.3, None),  # 45
        (-101.334, 1.6, (1.804, 46.5)),
        (291.094, 6.11, (1.59551, 39.2)),
        (-56.572, 7.0, None),
        (-177.302, 3.38, (1.57501, 41.5)),
        (-67.188, 0.5, None),  # 50
        (184.403, 2.0, (1.883, 40.8)),
        (36.388, 9.94, (1.497, 81.5)),
        (-184.238, 0.81, None),
        (142.441, 8.64, (1.53775, 74.7)),
        (-41.209, 2.0, (1.72825, 28.5)),  # 55
        (-280.221, 0.2, None),
        (72.02, 8.51, (1.48749, 70.2)),
        (-57.258, 10.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),  # 60
        (INF, 15.78, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12013520B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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

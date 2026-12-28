"""US8441738B2/example-3: zoom lens, 30 elements, 10.26 to 118 mm, f/1.84 to 2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d20, d30, d33, d40, d47, d52
    1: (10.26, 1.84, 37.94, 5.0, 126.78, 3.75, 51.74, 1.0, 11.0),
    2: (28.86, 1.87, 15.5, 70.77, 31.35, 18.5, 54.65, 9.82, 14.18),
    3: (118.0, 2.05, 3.88, 123.25, 3.21, 2.0, 45.0, 13.39, 12.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (-3670.25, 7.57894e-07, -8.83997e-10, 2.46028e-13),
    35: (-5.20666, 4.49636e-07, -2.19653e-10, -2.47346e-14),
}  # fmt: skip


def rows(d20, d30, d33, d40, d47, d52):
    """Surfaces 1 to 55: radius, thickness, (index, Abbe number)."""
    return [
        (195.383, 3.8, (1.7432, 49.3)),  # 1
        (88.065, 24.76, None),
        (770.513, 3.3, (1.6968, 55.5)),
        (139.82, 22.05, None),
        (-225.055, 3.2, (1.6516, 58.5)),  # 5
        (531.264, 0.2, None),
        (202.552, 11.51, (1.902, 25.1)),
        (-2848.156, 4.29, None),
        (-541.708, 5.54, (1.43387, 95.1)),
        (-305.166, 1.9, None),  # 10
        (INF, 20.5, (1.497, 81.5)),
        (-98.503, 3.6, (1.738, 32.3)),
        (-145.857, 22.77, None),
        (317.012, 3.8, (1.72342, 38)),
        (94.373, 16.97, (1.497, 81.5)),  # 15
        (-1523.805, 0.2, None),
        (145.693, 16.68, (1.43387, 95.1)),
        (-214.06, 0.2, None),
        (139.178, 5.81, (1.59282, 68.6)),
        (254.681, d20, None),  # 20
        (1199.135, 2.0, (1.59282, 68.6)),
        (56.0, 0.5, (1.61937, 19.2)),
        (34.8, 9.81, None),
        (-54.192, 2.0, (1.59282, 68.6)),
        (89.921, 5.18, None),  # 25
        (-143.322, 2.7, (1.69895, 30.1)),
        (-92.651, 2.0, (1.497, 81.5)),
        (542.666, 0.2, None),
        (105.168, 4.6, (1.84666, 23.8)),
        (-279.647, d30, None),  # 30
        (-104.337, 1.7, (1.788, 47.4)),
        (216.161, 2.9, (1.84666, 23.9)),
        (-841.671, d33, None),
        (INF, 1.5, None),  # 34: stop
        (78.603, 7.2, (1.66672, 48.3)),  # 35
        (-75.594, 2.0, (1.497, 81.5)),
        (39.839, 0.79, None),
        (41.367, 8.73, (1.497, 81.5)),
        (-101.796, 1.8, (1.804, 46.6)),
        (-254.594, d40, None),  # 40
        (1876.7, 5.68, (1.80809, 22.8)),
        (-65.792, 0.2, None),
        (-85.558, 2.0, (1.902, 25.1)),
        (51.288, 8.93, (1.497, 81.5)),
        (-115.293, 0.2, None),  # 45
        (254.253, 3.0, (1.80809, 22.8)),
        (-2366.247, d47, None),
        (64.755, 11.0, (1.497, 81.5)),
        (-54.022, 1.8, (1.902, 25.1)),
        (423.189, 0.2, None),  # 50
        (150.873, 6.69, (1.80809, 22.8)),
        (-91.538, d52, None),
        (INF, 50.0, (1.6968, 55.5)),
        (INF, 19.0, (1.51633, 64.1)),
        (INF, 10.0, None),  # 55
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8441738B2/example-3")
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

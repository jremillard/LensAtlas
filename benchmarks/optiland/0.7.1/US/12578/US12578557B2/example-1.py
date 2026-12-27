"""US12578557B2/example-1: zoom lens, 24 elements, 24.72 to 116.36 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d15, d27, d33, d37, d40
    1: (24.72, 2.91, 37.12, 0.9, 24.92, 17.38, 8.7, 1.5, 13.65, 0.8),
    2: (61.33, 2.91, None, 29.26, 9.35, 5.86, 5.14, 5.17, 15.48, 10.38),
    3: (116.36, 2.91, None, 50.55, 0.84, 1.5, 2.79, 4.79, 26.81, 6.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, 1.28501e-06, -9.97125e-10, 7.44439e-12, -2.1375e-14, 1.8014e-17),
    30: (0.0, -6.17655e-06, -9.03755e-10, -1.77689e-11, 4.08615e-14, -4.01447e-17),
    38: (0.0, -6.43322e-06, 1.45019e-08, -1.53727e-10, 6.74684e-13, -1.13415e-15),
}  # fmt: skip


def rows(d5, d14, d15, d27, d33, d37, d40):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (287.836, 2.2, (1.84666, 23.8)),  # 1
        (117.04, 8.77, (1.497, 81.5)),
        (-463.649, 0.15, None),
        (76.445, 7.27, (1.72916, 54.7)),
        (288.757, d5, None),  # 5
        (130.63, 1.4, (1.883, 40.8)),
        (24.178, 6.11, None),
        (-231.647, 1.0, (1.53775, 74.7)),
        (43.461, 0.1, None),
        (37.552, 3.58, (1.85478, 24.8)),  # 10
        (74.422, 4.1, None),
        (-29.397, 1.1, (1.497, 81.5)),
        (560.309, 2.5, (1.85478, 24.8)),
        (-82.474, d14, None),
        (INF, d15, None),  # 15: stop
        (44.442, 4.32, (1.89286, 20.4)),
        (-8802.889, 0.12, None),
        (40.767, 1.5, (2.001, 29.1)),
        (23.094, 11.28, (1.497, 81.5)),
        (-29.992, 0.29, None),  # 20
        (-29.172, 1.4, (2.00069, 25.5)),
        (474.342, 2.01, None),
        (84.351, 5.21, (1.497, 81.5)),
        (-52.194, 0.82, None),
        (-104.554, 0.5, (1.59022, 30.1)),  # 25
        (-77.348, 1.3, (1.48749, 70.2)),
        (111.339, d27, None),
        (46.242, 9.43, (1.497, 81.5)),
        (-58.476, 0.15, None),
        (63.823, 0.16, (1.59022, 30.1)),  # 30
        (82.814, 1.35, (1.95906, 17.5)),
        (46.54, 5.0, (2.001, 29.1)),
        (609.389, d33, None),
        (186.529, 3.09, (1.95906, 17.5)),
        (-171.732, 0.15, None),  # 35
        (-324.395, 1.1, (1.77047, 29.7)),
        (33.303, d37, None),
        (-29.257, 0.45, (1.59022, 30.1)),
        (-25.615, 1.6, (1.72916, 54.7)),
        (-94.099, d40, None),  # 40
        (47.581, 6.51, (1.48749, 70.2)),
        (INF, 14.59, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12578557B2/example-1")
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

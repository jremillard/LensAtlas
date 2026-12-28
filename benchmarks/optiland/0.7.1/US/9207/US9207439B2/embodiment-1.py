"""US9207439B2/embodiment-1: zoom lens, 26 elements, 21 to 125.94 mm, f/2.77 to 3.66. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d17, d21, d24, d27
    1: (21.0, 2.77, 35.54, 0.33, 4.0, 51.63, 20.8),
    2: (87.93, 2.77, 9.68, 57.49, 4.65, 3.71, 10.92),
    3: (125.94, 3.66, 6.79, 65.29, 1.5, 7.98, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (12.0165, 1.16984e-07, 1.11912e-12, -1.51242e-13, 3.85104e-17, 1.41344e-20, -1.18054e-23, -8.19975e-29),
    7: (-11.8533, -6.94943e-08, -3.69208e-11, 1.3436e-13, -1.06729e-16, 2.80086e-20, 2.67232e-23, -1.39898e-26),
}  # fmt: skip


def rows(d17, d21, d24, d27):
    """Surfaces 1 to 46: radius, thickness, (index, Abbe number)."""
    return [
        (170.25, 2.7, (1.7725, 49.6)),  # 1
        (43.763, 25.14, None),
        (-115.047, 2.2, (1.801, 35)),
        (230.743, 0.94, None),
        (129.092, 8.18, (1.95906, 17.5)),  # 5
        (-538.566, 0.5, None),
        (159.298, 9.89, (1.60311, 60.6)),
        (-141.049, 10.27, None),
        (-71.186, 4.0, (1.84666, 23.8)),
        (-84.133, 9.71, None),  # 10
        (513.979, 1.4, (1.84666, 23.8)),
        (64.655, 10.82, (1.497, 81.5)),
        (-401.208, 0.2, None),
        (261.225, 4.14, (1.497, 81.5)),
        (-666.893, 0.2, None),  # 15
        (168.426, 8.46, (1.7725, 49.6)),
        (-121.781, d17, None),
        (40.751, 1.2, (2.001, 29.1)),
        (27.661, 8.31, None),
        (-57.166, 1.2, (1.883, 40.8)),  # 20
        (85.066, d21, None),
        (85.066, 5.57, (1.72047, 34.7)),
        (-46.45, 1.0, (1.497, 81.5)),
        (617.097, d24, None),
        (-46.699, 1.0, (1.7725, 49.6)),  # 25
        (61.45, 3.6, (1.92286, 18.9)),
        (-276.523, d27, None),
        (INF, 1.5, None),  # 28: stop
        (287.05, 3.27, (1.7725, 49.6)),
        (-141.93, 0.15, None),  # 30
        (56.654, 4.14, (1.7725, 49.6)),
        (328.106, 0.15, None),
        (72.796, 7.66, (1.48749, 70.2)),
        (-46.43, 1.0, (1.883, 40.8)),
        (-1118.9, 11.08, None),  # 35
        (81.963, 4.95, (1.60311, 60.6)),
        (-67.745, 0.1, None),
        (22.373, 5.55, (1.48749, 70.2)),
        (417.864, 1.0, (1.80518, 25.4)),
        (20.325, 4.23, None),  # 40
        (44.412, 4.87, (1.48749, 70.2)),
        (-28.306, 1.0, (2.00069, 25.5)),
        (46.691, 10.21, None),
        (92.235, 5.5, (1.92286, 18.9)),
        (-39.615, 1.0, (2.00069, 25.5)),  # 45
        (-73.486, 50.03, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9207439B2/embodiment-1")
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

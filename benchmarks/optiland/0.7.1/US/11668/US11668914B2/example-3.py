"""US11668914B2/example-3: zoom lens, 27 elements, 72.45 to 193 mm, f/2.83 to 2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d35, d39, d41, d47
    1: (72.4497, 2.83239, 16.8306, 1.0, 47.7393, 1.0, 2.4, 20.1578, 9.2347, 1.094265),
    2: (120.0003, 2.89398, None, 24.4387, 22.3112, 2.9893, 5.2518, 20.0419, 6.4988, 1.059679),
    3: (193.0002, 2.92822, None, 44.9034, 1.0, 3.8358, 3.0651, 26.0482, 2.6792, 1.069032),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    30: (9.97221, -3.94139e-06, -6.42008e-09, 9.84655e-11, -2.27304e-13, -2.10054e-17, 2.3109e-18),
    31: (-5.11777, 9.64e-07, -3.12961e-09, 9.40918e-11, -1.49427e-13, -4.27405e-16, 3.25178e-18),
}  # fmt: skip


def rows(d6, d16, d18, d35, d39, d41, d47):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (131.2282, 2.4, (1.90366, 31.3)),  # 1
        (79.0397, 1.4, None),
        (80.37, 9.5, (1.497, 81.6)),
        (INF, 0.2, None),
        (76.8358, 8.9, (1.437, 95.1)),  # 5
        (1898.6547, d6, None),
        (487.4325, 3.8, (1.60562, 43.7)),
        (-192.0274, 0.2, None),
        (856.4336, 1.5, (1.6968, 55.5)),
        (40.435, 9.625, None),  # 10
        (-84.6589, 1.5, (1.48749, 70.4)),
        (47.1828, 0.01, (1.56732, 42.8)),
        (47.1828, 6.2, (1.90366, 31.3)),
        (-305.2809, 3.4131, None),
        (-53.2587, 1.5, (1.60311, 60.7)),  # 15
        (319.5297, d16, None),
        (64.0495, 6.4, (1.8045, 39.6)),
        (-141.7141, d18, None),
        (60.124, 3.5, (1.497, 81.6)),
        (171.5708, 2.7, None),  # 20
        (INF, 3.0, None),  # 21: stop
        (-173.7603, 3.79, (1.437, 95.1)),
        (-44.7702, 0.01, (1.56732, 42.8)),
        (-44.7702, 1.2, (1.84666, 23.8)),
        (50.1478, 2.4, None),  # 25
        (35.4374, 1.5, (1.84666, 23.8)),
        (27.2542, 0.01, (1.56732, 42.8)),
        (27.2542, 6.0, (1.497, 81.6)),
        (342.129, 0.3, None),
        (82.9525, 5.4, (1.58578, 59.5)),  # 30
        (-60.736, 3.0, None),
        (-43.7303, 1.4, (1.6935, 53.2)),
        (-320.3249, 0.01, (1.56732, 42.8)),
        (-320.3249, 3.7, (1.85883, 30)),
        (-43.1887, d35, None),  # 35
        (INF, 3.3, (1.86966, 20)),
        (-46.4584, 0.01, (1.56732, 42.8)),
        (-46.4584, 0.7, (1.70154, 41.1)),
        (35.1327, d39, None),
        (491.7514, 4.2, (1.84666, 23.8)),  # 40
        (-61.6507, d41, None),
        (-46.9831, 1.4, (1.84666, 23.8)),
        (117.6471, 0.2, None),
        (49.6263, 5.0, (1.717, 47.9)),
        (464.3283, 31.0, None),  # 45
        (INF, 2.1, (1.5168, 64.2)),
        (INF, d47, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11668914B2/example-3")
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

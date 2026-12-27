"""US12663622B2/example-1: zoom lens, 18 elements, 14.558 to 26.927 mm, f/4.14 to 5.68. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d21, d25, d29
    1: (14.5582, 4.13947, 56.9492, 20.3915, 2.8898, 6.6091, 13.4),
    2: (19.8039, 4.78588, None, 9.7847, 2.1657, 7.8261, 19.9157),
    3: (26.9273, 5.6802, None, 2.1029, 1.4543, 8.0849, 30.3717),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.910375, 2.25898e-05, -4.12855e-07, 3.68903e-09, -2.27397e-11, 7.14463e-14, -9.62268e-17),
    4: (-0.949882, 6.97194e-05, -9.8961e-07, 1.51689e-08, -1.43321e-10, 6.56888e-13, -1.20294e-15),
    18: (0.0, -6.56399e-05, 2.10293e-08, 2.51435e-09, 2.03077e-11, 0.0, 0.0),
    19: (0.0, 6.18242e-06, -1.38698e-07, 9.61955e-11, -3.43267e-11, 4.15133e-13, 0.0),
}  # fmt: skip


def rows(d8, d21, d25, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (45.7963, 1.5, (1.8042, 46.5)),  # 1
        (16.087, 5.1028, None),
        (23.2364, 3.4, (1.5338, 55.6)),
        (10.7692, 9.0826, None),
        (-59.5333, 1.2, (1.59283, 68.6)),  # 5
        (43.4044, 0.4646, None),
        (28.0987, 5.1922, (1.67196, 31.5)),
        (-70.6255, d8, None),
        (INF, 1.4, None),  # 9: stop
        (16.9182, 1.5, (1.77319, 49.6)),  # 10
        (7.3307, 0.01, (1.56732, 42.8)),
        (7.3307, 6.438, (1.70147, 40.9)),
        (-21.1683, 0.6751, None),
        (-16.1812, 0.6, (2.001, 29.1)),
        (15.971, 0.01, (1.56732, 42.8)),  # 15
        (15.971, 3.435, (1.497, 81.6)),
        (-77.8886, 0.2, None),
        (46.0805, 5.9482, (1.55332, 71.7)),
        (-13.0235, 0.2, None),
        (-344.2959, 1.97, (1.81012, 21.2)),  # 20
        (-45.0789, d21, None),
        (69.4141, 3.8658, (1.94595, 18)),
        (-31.1606, 0.01, (1.56732, 42.8)),
        (-31.1606, 0.6, (1.92119, 24)),
        (21.2612, d25, None),  # 25
        (-74.087, 7.7974, (1.497, 81.6)),
        (-13.4317, 0.01, (1.56732, 42.8)),
        (-13.4317, 1.2, (1.80309, 35.2)),
        (-32.9843, d29, None),
        (INF, 2.1, (1.5168, 64.2)),  # 30
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12663622B2/example-1")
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

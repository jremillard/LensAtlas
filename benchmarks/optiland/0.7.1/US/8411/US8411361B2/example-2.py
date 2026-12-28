"""US8411361B2/example-2: zoom lens, 13 elements, 5.17 to 17.249 mm, f/3.76 to 4.94. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d8, d13, d19, d22, d29
    1: (5.17, 3.76, 40.04, 0.8, 7.4419, 7.9695, 4.2568, 0.605152),
    2: (11.2098, 4.16, 19.575, 5.5202, 2.7214, 3.6539, 8.572, 0.607388),
    3: (17.2492, 4.94, 12.865, 7.0423, 1.2, 1.0129, 11.2124, 0.609021),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (2.5697, -1.8926e-04, 2.5173e-06, -1.4034e-07, 2.4381e-09),
    8: (-9.3113, -1.8575e-04, 4.9028e-06, -1.581e-07, 2.7804e-09),
    10: (-10.0, 5.0868e-03, -4.3832e-04, 3.088e-05, -9.0219e-07),
    15: (-1.3576, 1.8906e-04, 2.766e-05, -3.572e-06, 2.0181e-07),
    20: (-0.5617, -2.3841e-04, 5.9719e-06, -1.4096e-07, 2.2681e-10),
}  # fmt: skip


def rows(d8, d13, d19, d22, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (50.9922, 0.85, (1.84666, 23.78)),  # 1
        (9.1552, 0.97, None),
        (12.3231, 1.84, (1.48794, 70.23)),
        (22.7877, 1.0, None),
        (INF, 7.8, (1.834, 37.16)),  # 5
        (INF, 0.2, None),
        (15.8341, 2.43, (1.76802, 49.24)),
        (-19.4682, d8, None),
        (-224.1818, 0.8, (1.83441, 37.28)),
        (6.1045, 1.17, None),  # 10
        (-9.7846, 0.8, (1.755, 52.32)),
        (9.5561, 1.32, (1.92286, 18.9)),
        (-172.7064, d13, None),
        (INF, 0.2, None),  # 14: stop
        (9.1281, 1.43, (1.7433, 49.32)),  # 15
        (-20.0318, 0.2, None),
        (6.9066, 1.76, (1.58313, 59.37)),
        (-7.0086, 0.8, (1.883, 40.76)),
        (6.9729, d19, None),
        (12.6494, 3.0, (1.59201, 67.02)),  # 20
        (-5.7, 0.8, (1.84666, 23.78)),
        (-9.4395, d22, None),
        (37.3111, 2.17, (1.48749, 70.23)),
        (-6.3001, 1.18, (1.90366, 31.31)),
        (-54.4048, 1.0, None),  # 25
        (INF, 0.6, (1.54437, 70.51)),
        (INF, 1.1, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8411361B2/example-2")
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

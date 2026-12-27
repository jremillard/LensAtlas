"""US8125561B2/example-3: zoom lens, 10 elements, 4.426 to 20.227 mm, f/3.39 to 5.41. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d7, d11, d14, d19, d21
    1: (4.42584, 3.3867, 36.34, 0.28461, 5.30561, 3.45787, 3.30612, 0.80942),
    2: (9.46439, 4.532, None, 2.77053, 2.82303, 1.56268, 3.6832, 2.32179),
    3: (20.22743, 5.4128, None, 5.45705, 0.12812, 0.5, 3.27474, 3.80942),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.9371, 5.5247e-04, 0.0, 0.0, 0.0),
    6: (-1.4941, 1.1818e-04, 0.0, 0.0, 0.0),
    7: (-0.7572, 2.4976e-04, 0.0, 0.0, 0.0),
    8: (3.9299, -3.7667e-04, 3.4821e-04, 0.0, 0.0),
    9: (-2.3587, 4.0993e-03, -6.3075e-04, 0.0, 0.0),
    10: (-3.5865, 8.6669e-03, -1.8716e-04, 0.0, 0.0),
    11: (-3.9549, 9.2972e-04, 9.4486e-04, 0.0, 0.0),
    12: (-1.0261, -3.6334e-04, 0.0, 0.0, 0.0),
    15: (-0.6743, 1.9383e-03, 1.282e-04, 0.0, 0.0),
    16: (1.1097, -6.2873e-04, 0.0, 0.0, 0.0),
    19: (3.7194, 7.5159e-03, 5.3685e-04, 1.763e-04, 2.6154e-05),
    23: (-4.8434, -3.4168e-03, 7.8407e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d11, d14, d19, d21):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.0, None),  # 1
        (86.9809, 0.6, (1.82918, 24.06)),
        (8.5753, 1.2744, None),
        (INF, 6.1, (1.91048, 31.32)),
        (INF, 0.2, None),  # 5
        (7.5216, 1.7869, (1.59412, 67.02)),
        (-10.156, d7, None),
        (-7.2687, 0.6, (1.69661, 53.21)),
        (2.67, 0.2613, None),
        (3.3209, 0.9348, (1.63895, 23.27)),  # 10
        (10.2543, d11, None),
        (10.6592, 0.6419, (1.53296, 55.69)),
        (INF, 0.2, None),
        (INF, d14, None),  # 14: stop
        (3.1262, 1.8948, (1.53296, 55.69)),  # 15
        (-16.4049, 0.1744, None),
        (16.4713, 0.963, (1.49846, 81.54)),
        (-6.3526, 0.5, (1.82918, 24.06)),
        (10.4286, d19, None),
        (-3.0406, 0.5, (1.83945, 42.71)),  # 20
        (-11.1234, d21, None),
        (-66.6824, 1.8992, (1.53296, 55.69)),
        (-2.9552, 0.0, None),
        (INF, 0.2, None),
        (INF, 0.3, (1.51825, 64.14)),  # 25
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8125561B2/example-3")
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

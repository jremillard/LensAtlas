"""US10353184B2/example-3: zoom lens, 11 elements, 9.192 to 25.233 mm, f/1.48 to 2.95. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d2, d4, d8, d9, d17, d19, d23
    1: (9.1916, 1.48057, 40.7617, 0.4144, 15.3725, 10.3416, 1.28, 8.1242, 0.7228, 1.380553),
    2: (15.2295, 2.90325, None, 9.7595, 8.7803, 4.9164, 1.06, 8.7339, 3.8656, 1.411526),
    3: (25.23333, 2.94614, None, 22.0933, 5.6566, 1.04, 1.06, 11.8248, 6.5806, 1.380224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 9.2363e-05, -8.2443e-07, 3.5475e-09, -5.98128e-12, 0.0),
    4: (-1.30883, 1.16597e-04, -4.7886e-07, -3.78603e-09, 2.47111e-11, 0.0),
    10: (0.0, -4.52497e-05, 1.53233e-07, -2.92564e-09, 6.93609e-12, 0.0),
    11: (0.0, 8.03587e-05, -7.14482e-08, -1.65512e-09, 7.3678e-12, 0.0),
    16: (0.0, 6.68837e-05, -1.03225e-07, 1.25868e-08, 0.0, 0.0),
    17: (0.0, 5.17744e-05, 5.15309e-07, 2.64642e-08, 0.0, 0.0),
    18: (0.0, -6.91874e-05, -1.22432e-06, -1.06864e-08, 3.93438e-11, 4.03249e-19),
    19: (-48.0, -6.15781e-05, -2.15667e-06, 5.93216e-09, -3.99169e-11, -1.48595e-20),
    20: (-19.0, -1.65466e-03, 4.72767e-05, -6.48132e-07, 3.05812e-09, -9.44119e-23),
    21: (-5.4878, -1.52945e-03, 4.99629e-05, -7.24929e-07, 3.41515e-09, 5.19749e-21),
}  # fmt: skip


def rows(d2, d4, d8, d9, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (119.5008, 2.9522, (1.72916, 54.7)),  # 1
        (-186.0082, d2, None),
        (-98.9964, 1.0, (1.805, 40.9)),
        (18.5143, d4, None),
        (-10.7138, 0.3, (1.5168, 64.2)),  # 5
        (244.221, 0.005, (1.56732, 42.8)),
        (244.221, 1.0495, (2.00272, 19.3)),
        (-37.0517, d8, None),
        (INF, d9, None),  # 9: stop
        (14.7465, 5.5144, (1.55332, 71.5)),  # 10
        (-22.8404, 1.2632, None),
        (12.5126, 3.8202, (1.437, 95.1)),
        (-75.8391, 0.5273, None),
        (382.097, 0.3475, (1.84666, 23.8)),
        (10.6115, 1.47, None),  # 15
        (15.4342, 2.1853, (1.58575, 59.5)),
        (84.0121, d17, None),
        (16.2967, 2.7513, (1.6355, 23.9)),
        (275.1718, d19, None),
        (11.3547, 0.58, (1.6355, 23.9)),  # 20
        (6.8919, 2.1783, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10353184B2/example-3")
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

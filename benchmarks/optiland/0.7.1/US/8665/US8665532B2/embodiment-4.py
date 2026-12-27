"""US8665532B2/embodiment-4: zoom lens, 11 elements, 5.175 to 38.996 mm, f/3.27 to 6.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (5.1746, 3.27449, 39.7293, 0.3, 14.0819, 5.4812, 2.6162, 0.583028),
    2: (14.2158, 4.4312, None, 6.8326, 4.5756, 7.8806, 5.5913, 0.56305),
    3: (38.9965, 6.13257, None, 14.14, 0.3503, 17.1145, 3.051, 0.536266),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 2.42181e-04, -3.85749e-06, 1.1042e-08, 0.0, 0.0),
    6: (0.0, 1.93586e-04, 9.26366e-07, 1.44904e-06, -6.6425e-08, 1.17457e-09),
    12: (0.0, -1.92502e-04, 6.29467e-06, 5.69133e-06, -1.55884e-07, 0.0),
    13: (0.0, 1.11837e-03, 3.77708e-05, 3.76088e-06, 2.734e-07, 0.0),
    18: (0.0, -7.3607e-04, 7.42127e-05, -5.78154e-06, 1.59205e-07, -1.99102e-09),
    19: (0.0, -8.06576e-04, 7.40302e-05, -5.31681e-06, 9.49137e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (17.3656, 0.5, (1.92286, 20.9)),  # 1
        (11.5561, 0.01, (1.56732, 42.8)),
        (11.5561, 3.0164, (1.70154, 41.1)),
        (162.6191, d4, None),
        (158.8008, 0.3, (1.8047, 41)),  # 5
        (5.5752, 2.8679, None),
        (-12.4487, 0.4, (1.7725, 49.6)),
        (-2628.4767, 0.15, None),
        (16.1272, 0.9622, (1.94595, 18)),
        (934.2015, d10, None),  # 10
        (INF, 0.625, None),  # 11: stop
        (5.4533, 2.7367, (1.51776, 69.9)),
        (-14.0462, 0.15, None),
        (5.1944, 1.6248, (1.6968, 55.5)),
        (-173.7124, 0.01, (1.56732, 42.8)),  # 15
        (-173.7124, 0.3, (1.90366, 31.3)),
        (3.8385, d17, None),
        (9.6605, 1.3213, (1.5441, 56.1)),
        (25.7303, d19, None),
        (INF, 0.78, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665532B2/embodiment-4")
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

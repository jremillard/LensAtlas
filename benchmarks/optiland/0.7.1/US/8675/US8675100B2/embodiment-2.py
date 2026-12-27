"""US8675100B2/embodiment-2: zoom lens, 12 elements, 4.647 to 43.654 mm, f/3.21 to 6.13. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21, d23
    1: (4.6471, 3.20754, 42.4452, 0.3, 16.2859, 1.5, 2.3798, 5.0037, 0.793247),
    2: (14.2377, 4.74466, None, 7.4082, 5.5822, 8.4137, 2.4889, 4.8946, 0.773327),
    3: (43.6544, 6.12716, None, 17.3332, 0.6079, 12.7778, 4.8495, 2.534, 0.758693),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 7.09435e-06, 1.39413e-08, -3.55887e-10, 1.7942e-12, 0.0, 0.0),
    5: (0.0, -9.04835e-04, 6.38967e-05, -1.99616e-06, 2.89852e-08, -1.62345e-10, 0.0),
    6: (0.0, -1.12009e-03, 1.90764e-05, 2.12713e-06, -6.28475e-08, -1.45269e-09, 0.0),
    7: (0.0, 3.91664e-05, -3.88322e-06, 4.36023e-07, -6.37301e-09, 0.0, 0.0),
    12: (0.0, -4.60614e-04, -1.66676e-05, -6.31506e-06, 2.29012e-06, -2.84467e-07, 1.58823e-08),
    13: (0.0, 2.3783e-04, -2.99392e-05, 1.26348e-05, -1.02151e-06, 6.60245e-08, 1.78751e-09),
    17: (0.0, 1.55075e-03, 1.22167e-04, -6.78885e-06, 9.45007e-07, 0.0, 0.0),
    18: (0.0, -2.46048e-04, 1.29409e-05, 2.04153e-08, -1.93577e-08, 0.0, 0.0),
    20: (0.0, 1.37841e-03, -8.9531e-05, 5.88917e-06, -2.03229e-07, 2.85975e-09, 0.0),
    21: (0.0, 1.41685e-03, -9.96748e-05, 6.44922e-06, -2.09304e-07, 2.51268e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (18.1452, 0.65, (1.84666, 23.8)),  # 1
        (13.3398, 0.01, (1.56732, 42.8)),
        (13.3398, 3.2686, (1.58332, 59.1)),
        (-589.9518, d4, None),
        (87.4404, 0.3, (1.84973, 40.6)),  # 5
        (5.3701, 2.9977, None),
        (-26.6953, 0.4, (1.772, 50)),
        (28.6204, 0.15, None),
        (12.9288, 1.2049, (1.94595, 18)),
        (77.4251, d10, None),  # 10
        (INF, 0.4, None),  # 11: stop
        (4.7809, 1.9714, (1.51776, 69.9)),
        (-21.6748, 0.3805, None),
        (8.2762, 1.0491, (1.6968, 55.5)),
        (-36.8124, 0.01, (1.56732, 42.8)),  # 15
        (-36.8124, 0.3, (1.684, 31.3)),
        (4.4974, d17, None),
        (38.6214, 0.5, (1.684, 31.3)),
        (19.5551, d19, None),
        (28.6758, 1.3553, (1.58332, 59.1)),  # 20
        (-20.5708, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8675100B2/embodiment-2")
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

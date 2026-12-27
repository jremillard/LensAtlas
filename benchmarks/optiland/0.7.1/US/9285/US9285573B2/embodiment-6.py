"""US9285573B2/embodiment-6: zoom lens, 14 elements, 4.645 to 43.623 mm, f/3.2 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25, d27
    1: (4.6449, 3.19972, 42.5729, 0.3, 16.7452, 1.2038, 2.4727, 2.5492, 0.775059),
    2: (14.2406, 4.26584, None, 8.2464, 5.3138, 2.5, 2.5296, 6.5728, 0.758204),
    3: (43.6233, 5.82401, None, 15.8375, 0.3, 4.6538, 10.3801, 3.0, 0.75186),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -3.88394e-04, 4.99032e-05, -1.89039e-06, 3.10733e-08, -1.98706e-10, 0.0),
    8: (0.0, -7.25095e-04, 3.40011e-05, 2.96023e-06, -3.26939e-07, 1.83618e-08, -4.651e-10),
    9: (0.0, -6.24673e-05, 1.0363e-05, -1.79004e-06, 1.74942e-07, -6.10851e-09, 6.48782e-11),
    14: (0.0, -9.96181e-05, 9.15266e-05, -2.3778e-05, 5.74371e-06, -4.54685e-07, 9.77076e-09),
    15: (0.0, 1.01627e-03, 7.72953e-05, -1.8683e-06, 8.22156e-07, 2.13081e-07, -2.40496e-08),
    24: (0.0, -6.15277e-05, -2.15138e-06, -9.97641e-07, 3.46774e-09, 0.0, 0.0),
    25: (0.0, 1.92574e-05, -1.75853e-05, -4.83897e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (27.3656, 0.65, (1.84666, 23.8)),  # 1
        (17.507, 0.01, (1.56732, 42.8)),
        (17.507, 2.3114, (1.497, 81.6)),
        (66.5586, 0.15, None),
        (22.9943, 1.7006, (1.8042, 46.5)),  # 5
        (116.7725, d6, None),
        (423.0652, 0.3, (1.8047, 41)),
        (5.3807, 3.513, None),
        (-13.4968, 0.4, (1.772, 50)),
        (165.157, 0.15, None),  # 10
        (17.7775, 1.0883, (1.94595, 18)),
        (-142.5268, d12, None),
        (INF, 0.0, None),  # 13: stop
        (5.186, 2.1726, (1.51845, 70)),
        (-22.5098, 0.7073, None),  # 15
        (7.2658, 2.0739, (1.744, 44.7)),
        (-6.8313, 0.01, (1.56732, 42.8)),
        (-6.8313, 0.3, (1.90366, 31.3)),
        (4.4144, 1.2761, None),
        (13.9652, 0.8622, (1.497, 81.6)),  # 20
        (145.9388, d21, None),
        (139.6945, 0.3, (1.69878, 47.1)),
        (-139.6945, d23, None),
        (19.6977, 1.2989, (1.772, 50)),
        (126.9049, d25, None),  # 25
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9285573B2/embodiment-6")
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

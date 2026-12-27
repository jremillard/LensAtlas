"""US9285573B2/embodiment-4: zoom lens, 13 elements, 4.645 to 60.998 mm, f/3.24 to 5.89. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25
    1: (4.6449, 3.24252, 42.3856, 0.6275, 18.6962, 3.9936, 2.9427, 0.776174),
    2: (16.7994, 4.33845, None, 10.4291, 6.6413, 7.0403, 6.7, 0.743792),
    3: (60.9984, 5.88945, None, 17.5772, 0.3, 16.8915, 3.0528, 0.746207),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -8.58774e-05, 4.93898e-05, -1.93244e-06, 3.10404e-08, -1.96085e-10, 0.0),
    8: (0.0, -6.3234e-04, 3.47251e-05, 3.55755e-06, -3.27972e-07, 2.35443e-08, -6.48041e-10),
    9: (0.0, -1.52455e-04, -1.19476e-06, -6.60745e-07, 1.6532e-07, -7.45618e-09, 1.09719e-10),
    14: (0.0, -1.66766e-04, 9.35994e-05, -3.19597e-05, 5.97e-06, -4.56658e-07, 9.85421e-09),
    15: (0.0, 7.92875e-04, 4.44402e-05, -3.65432e-06, 2.43466e-07, 2.14983e-07, -2.39062e-08),
    22: (0.0, -5.26996e-05, 1.71711e-05, -5.23359e-07, 5.54034e-09, 0.0, 0.0),
    23: (0.0, -2.22035e-05, 1.08471e-05, -2.27154e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (36.5313, 0.65, (1.84666, 23.8)),  # 1
        (20.6056, 0.01, (1.56732, 42.8)),
        (20.6056, 3.696, (1.497, 81.6)),
        (495.9526, 0.15, None),
        (23.5765, 2.5619, (1.8042, 46.5)),  # 5
        (118.9821, d6, None),
        (-31.3617, 0.3, (1.8047, 41)),
        (5.8908, 3.3908, None),
        (-12.8021, 0.4, (1.772, 50)),
        (325.8828, 0.15, None),  # 10
        (19.1347, 1.1443, (1.94595, 18)),
        (-70.463, d12, None),
        (INF, 0.0, None),  # 13: stop
        (5.7266, 3.4248, (1.51845, 70)),
        (-31.2649, 1.371, None),  # 15
        (8.9437, 2.0587, (1.744, 44.7)),
        (-6.2326, 0.01, (1.56732, 42.8)),
        (-6.2326, 0.3, (1.90366, 31.3)),
        (5.566, 1.0931, None),
        (11.2432, 1.1527, (1.497, 81.6)),  # 20
        (65.754, d21, None),
        (14.7406, 1.594, (1.772, 50)),
        (93.1178, d23, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9285573B2/embodiment-4")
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

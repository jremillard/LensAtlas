"""US10302921B2/example-2: zoom lens, 21 elements, 9.14 to 168.679 mm, f/2.92 to 4.68. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d25, d29, d33, d37
    1: (9.14, 2.92024, 41.1653, 1.116, 39.2184, 26.5397, 1.4, 2.4482, 0.6975, 0.69558),
    2: (39.2679, 4.19501, None, 27.765, 16.0845, 10.3248, 6.5242, 5.6836, 5.0376, 0.663304),
    3: (168.6786, 4.68004, None, 51.0844, 1.5, 2.0, 4.3458, 11.8028, 0.6869, 0.689692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (3.11214, 1.03212e-04, -1.31145e-06, 1.23002e-08, -2.7909e-11, 0.0),
    10: (0.0, 6.91586e-05, -1.35742e-06, 1.23152e-08, -3.90378e-11, 0.0),
    14: (0.865812, -4.64753e-05, 1.29015e-08, -5.80993e-09, 5.71598e-11, -4.6971e-13),
    15: (0.0, -1.62558e-05, 3.5781e-07, -3.56827e-09, 3.35366e-11, 9.45027e-14),
    24: (0.0, -5.19668e-05, -1.43251e-06, 4.4256e-08, -6.32611e-10, -5.93428e-21),
    25: (0.0, -3.12527e-05, -1.54883e-06, 4.68541e-08, -6.31412e-10, 0.0),
    26: (0.0, 2.407e-06, -2.68502e-07, 1.30694e-08, -1.59341e-10, -3.94376e-13),
    30: (0.0, -1.72449e-05, 6.24338e-07, -1.10034e-08, 3.99473e-11, -1.4244e-14),
    31: (0.0, -3.75306e-05, 5.73499e-07, -1.0357e-08, 3.39158e-11, 3.30389e-20),
}  # fmt: skip


def rows(d6, d12, d13, d25, d29, d33, d37):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (90.0322, 1.5, (1.90366, 31.3)),  # 1
        (48.9183, 0.005, (1.56732, 42.8)),
        (48.9183, 7.07, (1.59282, 68.6)),
        (2233.0233, 0.15, None),
        (47.7291, 4.75, (1.59282, 68.6)),  # 5
        (205.6656, d6, None),
        (970.4098, 1.0, (1.95375, 32.3)),
        (15.0516, 7.44, None),
        (-25.0812, 1.2, (1.80525, 40.9)),
        (64.0641, 0.32, None),  # 10
        (40.8756, 3.54, (1.94595, 18)),
        (-66.9438, d12, None),
        (INF, d13, None),  # 13: stop
        (14.0268, 4.6, (1.77182, 49.6)),
        (300.0, 0.84, None),  # 15
        (17.1666, 4.4, (1.497, 81.6)),
        (-13.9769, 0.005, (1.56732, 42.8)),
        (-13.9769, 0.5, (1.883, 40.8)),
        (11.5068, 2.04, None),
        (18.9349, 3.35, (1.55032, 75.5)),  # 20
        (-19.0431, 0.005, (1.56732, 42.8)),
        (-19.0431, 0.5, (1.84666, 23.8)),
        (-37.1808, 1.31, None),
        (35.167, 1.79, (1.6882, 31.1)),
        (2000.0, d25, None),  # 25
        (67.7194, 2.76, (1.6882, 31.1)),
        (-17.4697, 0.005, (1.56732, 42.8)),
        (-17.4697, 0.5, (1.8042, 46.5)),
        (14.9709, d29, None),
        (49.6309, 4.65, (1.80525, 40.9)),  # 30
        (-28.9089, 2.1, None),
        (-15.6975, 0.8, (1.94595, 18)),
        (-43.2539, d33, None),
        (-45.1849, 3.5, (1.80518, 25.5)),
        (-18.6568, 7.17, None),  # 35
        (INF, 2.3, (1.5168, 64.2)),
        (INF, d37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10302921B2/example-2")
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

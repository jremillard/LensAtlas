"""US9285573B2/embodiment-8: zoom lens, 13 elements, 4.645 to 43.624 mm, f/3.2 to 5.81. Optiland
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
    1: (4.645, 3.20252, 42.6783, 0.3693, 16.0481, 2.1709, 2.5708, 0.779205),
    2: (14.241, 4.26837, None, 8.4012, 5.2222, 4.8185, 5.5894, 0.748158),
    3: (43.6241, 5.81038, None, 15.6921, 0.3, 13.3777, 3.9214, 0.768349),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -3.91513e-04, 4.98664e-05, -1.89044e-06, 3.10698e-08, -1.99335e-10, 0.0),
    8: (0.0, -7.40892e-04, 3.46511e-05, 3.1037e-06, -3.2909e-07, 1.82092e-08, -4.80007e-10),
    9: (0.0, 1.10557e-05, 9.63559e-06, -1.78891e-06, 1.7452e-07, -6.09446e-09, 6.73871e-11),
    14: (0.0, -1.09054e-04, 7.98463e-05, -2.54906e-05, 5.451e-06, -4.54685e-07, 9.77076e-09),
    15: (0.0, 1.08055e-03, 5.91226e-05, -4.56934e-06, 7.60109e-07, 2.13081e-07, -2.40496e-08),
    19: (0.0, 5.19188e-04, 5.37414e-05, -6.41731e-07, -5.83048e-07, 0.0, 0.0),
    22: (0.0, 4.86875e-06, 3.83391e-06, -7.12995e-07, 8.21904e-10, 0.0, 0.0),
    23: (0.0, 1.72646e-04, -1.23123e-05, -2.90937e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (26.522, 0.65, (1.84666, 23.8)),  # 1
        (17.3235, 0.01, (1.56732, 42.8)),
        (17.3235, 2.4624, (1.497, 81.6)),
        (61.0724, 0.15, None),
        (21.02, 1.9966, (1.8042, 46.5)),  # 5
        (81.4113, d6, None),
        (308.5455, 0.3, (1.8047, 41)),
        (5.2862, 3.5824, None),
        (-13.4204, 0.4, (1.772, 50)),
        (-648.304, 0.15, None),  # 10
        (20.4437, 1.0424, (1.94595, 18)),
        (-93.283, d12, None),
        (INF, 0.0, None),  # 13: stop
        (5.1688, 3.0235, (1.51845, 70)),
        (-19.5814, 0.823, None),  # 15
        (7.3813, 2.0811, (1.74338, 44.7)),
        (-5.5235, 0.01, (1.56732, 42.8)),
        (-5.5235, 0.3, (1.90453, 29.3)),
        (5.4114, 1.139, None),
        (-48.3233, 0.9049, (1.52625, 52.4)),  # 20
        (58.1395, d21, None),
        (14.9294, 2.1332, (1.772, 50)),
        (-47.8398, d23, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9285573B2/embodiment-8")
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

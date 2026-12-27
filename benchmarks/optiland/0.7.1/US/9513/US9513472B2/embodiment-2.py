"""US9513472B2/embodiment-2: zoom lens, 17 elements, 4.64 to 103.103 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d25, d27, d31
    1: (4.6398, 2.90008, 40.8126, 0.5, 39.0933, 1.5016, 5.3571, 2.2366, 0.864892),
    2: (21.8696, 2.89986, None, 22.061, 5.1449, 16.1964, 1.996, 2.2811, 0.865199),
    3: (103.1025, 2.90043, None, 51.523, 0.5, 9.0765, 12.982, 0.8, 0.851218),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, 4.38493e-05, 5.30075e-07, -6.11003e-09, 1.52956e-11, 8.30852e-15, 0.0),
    8: (0.0, 5.58387e-05, 5.27818e-07, 2.21787e-08, -8.88913e-11, -4.52816e-13, 0.0),
    16: (0.0, 2.00544e-05, -1.35728e-06, 1.31657e-07, -3.41192e-09, 4.2087e-11, -1.53813e-16),
    17: (0.0, 4.71991e-05, -2.53319e-06, 2.18726e-07, -6.02035e-09, 7.24108e-11, -5.87135e-16),
    22: (0.0, -1.09419e-04, -5.79182e-07, 5.91557e-08, -1.17679e-09, 0.0, 0.0),
    23: (0.0, 5.14361e-05, -3.30779e-07, 4.96534e-08, -1.06024e-09, 0.0, 0.0),
    26: (0.0, -1.54005e-04, 2.1639e-06, -1.24191e-07, 1.33463e-09, 0.0, 0.0),
    27: (0.0, 1.04292e-04, 8.68906e-06, -3.8225e-07, 5.58455e-09, 0.0, 0.0),
    28: (0.0, 1.46492e-03, -1.95582e-05, 2.74882e-07, -4.53479e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (84.4104, 1.4, (1.84666, 23.8)),  # 1
        (54.7873, 0.01, (1.56732, 42.8)),
        (54.7873, 5.47, (1.497, 81.6)),
        (-307.3383, 0.15, None),
        (44.9675, 3.43, (1.59282, 68.6)),  # 5
        (107.8255, d6, None),
        (283.4218, 0.7, (1.805, 41)),
        (12.2746, 5.1669, None),
        (-26.0349, 0.65, (1.7725, 49.6)),
        (12.3994, 0.01, (1.56732, 42.8)),  # 10
        (12.3994, 3.66, (1.92286, 20.9)),
        (-63.9698, 1.4152, None),
        (-17.655, 0.55, (1.84666, 23.8)),
        (-39.0409, d14, None),
        (INF, 1.0, None),  # 15: stop
        (14.597, 2.66, (1.58332, 59.1)),
        (195.6041, 2.6314, None),
        (14.3568, 4.2, (1.48749, 70.4)),
        (-13.6643, 0.01, (1.56732, 42.8)),
        (-13.6643, 0.8, (1.64769, 33.8)),  # 20
        (14.7644, 2.9, None),
        (13.3766, 3.48, (1.51776, 69.9)),
        (-25.0, d23, None),
        (21.3321, 0.5, (1.497, 81.6)),
        (9.3854, d25, None),  # 25
        (18.0685, 3.3, (1.5441, 56.1)),
        (-17.9786, d27, None),
        (-11.2647, 1.09, (1.5441, 56.1)),
        (440.7457, 1.0, None),
        (INF, 0.78, (1.5168, 64.2)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9513472B2/embodiment-2")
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

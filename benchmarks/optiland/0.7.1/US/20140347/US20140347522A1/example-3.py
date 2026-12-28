"""US20140347522A1/example-3: zoom lens, 22 elements, 14.43 to 145.4 mm, f/3.67 to 5.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d6, d15, d28, d32, d34
    1: (14.43, 3.6708, 1.133, 21.7353, 1.4374, 12.1029, 1.03),
    2: (57.85, 5.4085, 24.2823, 5.4909, 6.0872, 7.4531, 19.1189),
    3: (145.4, 5.9148, 41.7003, 1.7, 3.6419, 9.8984, 24.825),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (0.0, 1.19556e-05, -5.12224e-08, 4.21707e-10, 2.89639e-12),
    17: (0.0, -4.81203e-05, -6.04617e-07, 2.40398e-08, -4.15344e-10),
    18: (0.0, 0.000117843, -9.32847e-07, 2.61092e-08, -4.24829e-10),
    21: (0.0, -5.75515e-06, -1.80638e-07, 2.44731e-09, -5.4334e-12),
}  # fmt: skip


def rows(d6, d15, d28, d32, d34):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (109.0553, 1.5, (1.90366, 31.31)),  # 1
        (52.5697, 0.01, (1.56732, 42.84)),
        (52.5697, 5.57, (1.497, 81.61)),
        (-146.2327, 0.2, None),
        (39.5728, 3.97, (1.618, 63.39)),  # 5
        (112.3407, d6, None),
        (79.0234, 0.2, (1.5146, 49.96)),
        (65.0676, 0.9, (1.91082, 35.25)),
        (12.3717, 4.1854, None),
        (-23.873, 0.75, (1.91082, 35.25)),  # 10
        (42.3962, 0.493, None),
        (28.5426, 3.373, (1.92286, 20.88)),
        (-24.6589, 1.015, None),
        (-14.8587, 0.75, (1.7725, 49.62)),
        (-49.5781, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (13.2954, 3.248, (1.58313, 59.46)),
        (-32.0948, 0.2, None),
        (62.5251, 0.62, (1.86188, 42.08)),
        (15.8491, 2.02, None),  # 20
        (61.739, 2.85, (1.58313, 59.46)),
        (-15.2253, 0.01, (1.56732, 42.84)),
        (-15.2253, 0.6, (1.90766, 33.41)),
        (-25.8791, 1.02, None),
        (109.2068, 0.58, (1.91082, 35.25)),  # 25
        (20.0859, 0.01, (1.56732, 42.84)),
        (20.0859, 3.7247, (1.61882, 64.32)),
        (-16.2282, d28, None),
        (51.3428, 1.683, (1.80518, 25.46)),
        (-75.7267, 0.01, (1.56732, 42.84)),  # 30
        (-75.7267, 0.6, (1.8042, 46.5)),
        (15.6073, d32, None),
        (-18.5559, 0.9, (1.80518, 25.46)),
        (-28.5021, d34, None),
        (-152.2485, 2.3543, (1.72916, 54.67)),  # 35
        (-38.5471, 11.0, None),
        (INF, 4.2, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20140347522A1/example-3")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

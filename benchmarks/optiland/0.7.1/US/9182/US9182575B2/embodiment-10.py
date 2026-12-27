"""US9182575B2/embodiment-10: zoom lens, 8 elements, 4.659 to 22.119 mm, f/2.91 to 6.13. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (4.6588, 2.90561, 41.009, 14.7264, 4.9288, 2.2595, 0.725801),
    2: (10.15, 4.46552, None, 4.2856, 9.6091, 3.6533, 0.732536),
    3: (22.1189, 6.13304, None, 0.3, 24.0017, 2.9833, 0.655381),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.96052e-05, -5.44364e-06, 1.84959e-07, -1.85294e-09, 0.0, 0.0, 0.0),
    2: (-0.701947, -6.24141e-06, -1.63099e-05, 1.31846e-06, -1.11371e-07, 5.01378e-09, -9.87969e-11, 5.64359e-13),
    5: (0.0, -2.75821e-04, -3.29535e-05, 8.16234e-06, -1.41592e-06, 1.1237e-07, -3.21408e-09, 0.0),
    14: (0.0, -1.38176e-05, -6.21437e-05, 9.32874e-06, -5.46078e-07, 9.60122e-09, 0.0, 0.0),
    15: (0.0, 2.21664e-04, -1.07372e-04, 1.35168e-05, -7.2881e-07, 1.26395e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (77.766, 0.3, (1.8047, 41)),  # 1
        (4.626, 1.943, None),
        (8.929, 1.504, (2.0196, 21.5)),
        (16.941, d4, None),
        (5.7, 1.196, (1.80359, 40.8)),  # 5
        (27.403, 0.15, None),
        (5.358, 1.533, (1.497, 81.6)),
        (23.321, 0.01, (1.56732, 42.8)),
        (23.321, 0.3, (1.84666, 23.8)),
        (3.774, 0.635, None),  # 10
        (23.146, 0.7, (1.83481, 42.7)),
        (-23.146, 0.448, None),
        (INF, d13, None),  # 13: stop
        (16.735, 1.362, (1.51845, 70)),
        (-35.046, d15, None),  # 15
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9182575B2/embodiment-10")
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

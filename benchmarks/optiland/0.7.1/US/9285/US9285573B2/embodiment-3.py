"""US9285573B2/embodiment-3: zoom lens, 13 elements, 4.645 to 52.399 mm, f/3.22 to 5.86. Optiland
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
    1: (4.645, 3.22157, 42.597, 0.4906, 17.657, 3.8367, 2.6602, 0.775547),
    2: (15.5999, 4.34379, None, 8.9958, 5.6905, 6.4278, 6.7, 0.75194),
    3: (52.3994, 5.85721, None, 16.5, 0.3, 16.0843, 3.0, 0.74303),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -1.78054e-04, 4.87857e-05, -1.92618e-06, 3.11771e-08, -1.98035e-10, 0.0),
    8: (0.0, -6.15715e-04, 3.54329e-05, 3.39574e-06, -3.24029e-07, 2.30597e-08, -6.62002e-10),
    9: (0.0, -6.89382e-05, 4.47455e-06, -8.951e-07, 1.67335e-07, -7.34789e-09, 1.12687e-10),
    14: (0.0, -1.83783e-04, 8.23332e-05, -2.90236e-05, 5.73502e-06, -4.54757e-07, 9.77076e-09),
    15: (0.0, 9.56808e-04, 4.66025e-05, -2.44285e-06, 2.23228e-07, 2.13081e-07, -2.40496e-08),
    22: (0.0, -6.6675e-05, 1.44621e-05, -6.43388e-07, 5.48989e-09, 0.0, 0.0),
    23: (0.0, -2.27364e-05, 6.22248e-06, -3.33711e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (32.9866, 0.65, (1.84666, 23.8)),  # 1
        (19.2921, 0.01, (1.56732, 42.8)),
        (19.2921, 2.8835, (1.497, 81.6)),
        (186.6254, 0.15, None),
        (22.8525, 2.1265, (1.8042, 46.5)),  # 5
        (113.6847, d6, None),
        (-56.7078, 0.3, (1.8047, 41)),
        (5.588, 3.506, None),
        (-11.5319, 0.4, (1.772, 50)),
        (-150.2604, 0.15, None),  # 10
        (22.7244, 1.0922, (1.94595, 18)),
        (-50.1729, d12, None),
        (INF, 0.0, None),  # 13: stop
        (5.47, 3.4254, (1.51845, 70)),
        (-27.2505, 1.1755, None),  # 15
        (9.0899, 1.9699, (1.744, 44.7)),
        (-6.5325, 0.01, (1.56732, 42.8)),
        (-6.5325, 0.3, (1.90366, 31.3)),
        (5.3201, 1.124, None),
        (10.0527, 1.224, (1.497, 81.6)),  # 20
        (58.5213, d21, None),
        (15.0645, 1.5397, (1.772, 50)),
        (89.615, d23, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9285573B2/embodiment-3")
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

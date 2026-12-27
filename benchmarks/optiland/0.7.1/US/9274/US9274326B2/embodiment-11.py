"""US9274326B2/embodiment-11: zoom lens, 7 elements, 3.595 to 16.682 mm, f/2.83 to 7.2. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (3.5955, 2.83057, 25.28675, 12.298, 2.3252, 1.6, 0.526299),
    2: (7.7081, 4.11051, None, 3.8976, 3.2593, 4.3834, 0.551432),
    3: (16.6816, 7.19689, None, 0.5, 2.3, 14.5417, 0.529913),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.5571e-03, -5.55554e-05, 8.13001e-07, -5.16454e-09, 0.0, 0.0, 0.0),
    2: (0.0, 9.93804e-04, 3.22831e-05, -8.61786e-07, -1.1059e-07, 0.0, 0.0, 0.0),
    3: (0.0, -4.7311e-04, 6.98924e-05, -5.72653e-06, 3.68389e-07, -1.60896e-08, 3.88946e-10, -3.95616e-12),
    4: (0.0, -5.05344e-04, 7.87312e-05, -6.64803e-06, 3.20949e-07, -6.54684e-09, 0.0, 0.0),
    9: (0.0, -1.00356e-02, -4.23711e-03, 1.10553e-03, -5.10811e-04, 7.74125e-05, 0.0, 0.0),
    10: (0.0, -5.82345e-03, -2.17327e-03, -7.89908e-04, 1.79971e-04, 0.0, 0.0, 0.0),
    11: (0.0, -5.2685e-03, 9.15284e-04, -4.86427e-05, -3.75981e-06, 0.0, 0.0, 0.0),
    12: (0.0, -4.64467e-03, 7.46853e-04, -2.92234e-05, -3.45687e-06, 0.0, 0.0, 0.0),
    13: (0.0, 6.55072e-05, 5.5636e-05, -2.07669e-06, 4.60303e-08, 0.0, 0.0, 0.0),
    14: (0.0, 3.18851e-03, -7.03962e-05, -3.34723e-07, 5.98192e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (2000.0, 0.3, (1.8047, 41)),  # 1
        (5.2315, 4.253, None),
        (8.5723, 2.3694, (2.102, 16.8)),
        (9.8971, d4, None),
        (INF, -0.2, None),  # 5: stop
        (3.5913, 2.9142, (1.59282, 68.6)),
        (-10.5495, 0.4, (1.92286, 20.9)),
        (-295.4639, 0.383, None),
        (3.3774, 0.6, (1.52996, 55.8)),
        (2.751, d10, None),  # 10
        (36.4095, 0.6, (1.52996, 55.8)),
        (9.3616, d12, None),
        (41.49, 2.2, (1.52996, 55.8)),
        (-6.7565, 0.31, None),
        (INF, 0.6, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274326B2/embodiment-11")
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

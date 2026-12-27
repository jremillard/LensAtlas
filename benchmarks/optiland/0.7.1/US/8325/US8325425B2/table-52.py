"""US8325425B2/table-52: zoom lens, 8 elements, 6.799 to 44.457 mm, f/3.53 to 6.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.7994, 3.53136, 32.0505, 0.5, 17.4263, 3.9465, 6.4503, 0.499356),
    2: (17.3321, 4.13883, None, 10.2297, 5.366, 4.4359, 9.24, 0.53412),
    3: (44.4573, 6.02867, None, 18.3237, 1.45, 18.988, 2.5357, 0.503814),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.17769e-05, 2.52415e-07, 0.0, 0.0),
    5: (-2.05246, 1.03297e-03, -6.21595e-06, 1.71504e-07, 9.00685e-10),
    9: (-0.368884, 4.03259e-05, 1.87605e-05, -4.20225e-06, 3.87468e-07),
    14: (0.0, 5.68131e-05, 5.49828e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (24.21902, 0.8, (1.92286, 20.9)),  # 1
        (17.02733, 3.0, (1.7725, 49.6)),
        (141.436, d3, None),
        (-74.12426, 1.0, (1.85976, 40.6)),
        (5.93476, 1.3922, None),  # 5
        (8.14754, 1.7, (1.94595, 18)),
        (14.57504, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.6015, 2.5, (1.77377, 47.2)),
        (13.28805, 0.4, (1.84666, 23.8)),  # 10
        (4.00087, 0.5, None),
        (11.41115, 1.5, (1.8042, 46.5)),
        (-89.00278, d13, None),
        (14.81798, 1.8, (1.58913, 61.3)),
        (-135.3392, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325425B2/table-52")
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

"""US8760771B2/example-5: zoom lens, 16 elements, 18.6 to 120 mm, f/3.48 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d18, d27, d29
    1: (18.6, 3.48, 36.29, 0.9, 24.74, 3.31, 7.48, 3.56, 35.608119),
    2: (50.0, 4.9, 15.28, 19.59, 6.8, 4.95, 5.84, 1.79, 57.990137),
    3: (120.0, 5.88, 6.49, 38.16, 1.53, 9.74, 1.05, 1.5, 73.12385),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, -3.62046e-05, -6.64907e-09, -8.20333e-10, 3.23308e-12, 1.82226e-14),
}  # fmt: skip


def rows(d6, d13, d15, d18, d27, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.5, None),  # 1
        (95.457, 2.0, (1.84666, 23.8)),
        (58.651, 7.76, (1.497, 81.5)),
        (6401.039, 0.15, None),
        (52.248, 6.39, (1.60311, 60.6)),  # 5
        (239.934, d6, None),
        (165.361, 1.45, (1.91082, 35.3)),
        (15.531, 7.54, None),
        (-49.402, 1.2, (1.7725, 49.6)),
        (66.413, 0.15, None),  # 10
        (30.087, 6.94, (1.84666, 23.8)),
        (-34.011, 1.1, (1.804, 46.6)),
        (87.371, d13, None),
        (100.574, 1.83, (1.8, 29.8)),
        (-68.699, d15, None),  # 15
        (-34.22, 0.7, (1.90366, 31.3)),
        (126.844, 1.5, (1.84666, 23.8)),
        (-120.827, d18, None),
        (22.762, 3.93, (1.51633, 64.1)),
        (-47.446, 0.83, None),  # 20
        (INF, 3.3, None),  # 21: stop
        (21.131, 5.11, (1.60311, 60.6)),
        (-22.97, 0.75, (1.84666, 23.8)),
        (34.807, 3.44, None),
        (-39.697, 0.7, (1.8, 29.8)),  # 25
        (11.148, 3.12, (1.84666, 23.8)),
        (89.644, d27, None),
        (52.726, 3.53, (1.68893, 31.1)),
        (-45.855, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8760771B2/example-5")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

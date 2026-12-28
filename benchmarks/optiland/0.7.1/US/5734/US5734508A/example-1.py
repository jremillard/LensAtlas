"""US5734508A/example-1: zoom lens, 16 elements, 24.7 to 116.5 mm, f/2.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d15, d21, d28
    1: (24.7, 2.6, 1.967, 14.0919, 5.7066, 39.3381),
    2: (50, None, 17.5864, 6.7887, 2.2679, 56.9369),
    3: (116.5, 5.9, 36.3302, 0.9512, 0.7991, 76.0792),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (0.0, 1.5685e-05, -2.039e-08, 2.6186e-11, 8.5042e-14),
    24: (0.0, -3.4324e-05, -7.4054e-08, -3.4715e-10, 1.0897e-12),
}


def rows(d5, d15, d21, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (176.802, 1.8, (1.86074, 23)),  # 1
        (65.95, 8.3, (1.713, 53.9)),
        (1066.144, 0.1, None),
        (51.972, 6.1, (1.77279, 49.5)),
        (147.189, d5, None),  # 5
        (245.722, 0.03, (1.49521, 56.3)),
        (107, 1.77, (1.84042, 43.4)),
        (13.685, 6.05, None),
        (-29.385, 1.6, (1.84042, 43.4)),
        (26.162, 2.3, (1.68893, 31.1)),  # 10
        (69.447, 0.1, None),
        (32.815, 5.6, (1.7552, 27.6)),
        (-22.698, 0.8, None),
        (-18.278, 1.6, (1.77279, 49.5)),
        (-65.05, d15, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (37.92, 3.3, (1.5168, 64.1)),
        (-37.92, 0.2, None),
        (21.224, 5.8, (1.5168, 64.1)),
        (-21.224, 1.8, (1.79631, 40.9)),  # 20
        (45.547, d21, None),
        (29.885, 5.0, (1.65844, 50.8)),
        (-29.885, 0.1, None),
        (62.246, 1.8, (1.79668, 45.4)),
        (26.783, 1.8, None),  # 25
        (-83.063, 1.7, (1.834, 37.4)),
        (19.258, 5.0, (1.51823, 58.9)),
        (-39.94, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5734508A/example-1")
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))

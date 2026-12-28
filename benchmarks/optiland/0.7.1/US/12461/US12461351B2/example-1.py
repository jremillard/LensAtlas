"""US12461351B2/example-1: zoom lens, 24 elements, 24.5 to 69.82 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d19, d26, d28, d31
    1: (24.5, 2.3, 41.45, 2.91, 43.82, 3.66, 6.24),
    2: (37.17, 2.29, 30.2, 25.41, 23.44, 7.77, 0.02),
    3: (69.82, 2.3, 17.22, 47.91, 3.05, 3.18, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.14842e-06, -1.72159e-10, 1.98738e-14),
    9: (0.0, -2.49108e-07, -6.83788e-12, 1.95803e-14),
    31: (0.0, 1.91955e-06, 1.03355e-10, 5.41766e-14),
}  # fmt: skip


def rows(d19, d26, d28, d31):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (991.548, 3.37, (1.804, 46.5)),  # 1
        (42.088, 20.25, None),
        (-163.489, 2.7, (1.804, 46.5)),
        (INF, 7.96, None),
        (-80.042, 2.7, (1.8044, 39.6)),  # 5
        (-162.452, 0.27, None),
        (144.276, 11.07, (1.85478, 24.8)),
        (-168.272, 14.52, None),
        (-73.99, 2.83, (1.804, 46.5)),
        (-123.907, 4.04, None),  # 10
        (6528.178, 10.26, (1.53775, 74.7)),
        (-92.11, 0.27, None),
        (126.599, 2.7, (1.85478, 24.8)),
        (61.81, 19.44, (1.43875, 94.7)),
        (-142.426, 0.27, None),  # 15
        (81.264, 12.15, (1.497, 81.5)),
        (-2294.246, 0.27, None),
        (215.783, 5.4, (1.53775, 74.7)),
        (1076.468, d19, None),
        (-1174.973, 1.25, (1.5941, 60.5)),  # 20
        (50.118, 4.93, None),
        (44841.95, 1.25, (1.804, 46.5)),
        (43.302, 5.77, (1.84666, 23.8)),
        (706.498, 5.08, None),
        (-57.278, 1.25, (1.788, 47.4)),  # 25
        (-285.305, d26, None),
        (-134.322, 1.4, (1.497, 81.5)),
        (408.233, d28, None),
        (INF, 1.0, None),  # 29: stop
        (60.61, 6.22, (1.8061, 40.9)),  # 30
        (-1152.003, d31, None),
        (35.091, 9.12, (1.51633, 64.1)),
        (183.068, 3.5, None),
        (51.347, 1.3, (2.001, 29.1)),
        (23.756, 12.77, (1.43875, 94.7)),  # 35
        (-75.115, 0.65, None),
        (75.629, 9.33, (1.89286, 20.4)),
        (-30.826, 1.3, (2.00069, 25.5)),
        (325.337, 0.2, None),
        (112.843, 1.2, (2.00069, 25.5)),  # 40
        (25.139, 3.3, (1.48749, 70.2)),
        (33.64, 10.03, None),
        (40.128, 5.68, (1.552, 70.7)),
        (199.989, 46.38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461351B2/example-1")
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

"""US11768348B2/example-16: zoom lens, 20 elements, 14 to 70 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d15, d20, d23, d27, d30, d32
    1: (14.0, 4.0, 48.0, 0.86, 43.02, 19.47, 1.68, 22.64, 0.2),
    2: (29.99, 4.0, 27.41, 22.76, 21.11, 8.41, 12.73, 12.92, 9.92),
    3: (70.0, 4.0, 12.52, 41.91, 1.96, 0.91, 20.24, 1.68, 21.16),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.8117, 1.59561e-06, -2.1492e-10, 1.13491e-13),
    23: (0.0, 4.02936e-06, -1.28229e-09, 6.75741e-12),
}  # fmt: skip


def rows(d15, d20, d23, d27, d30, d32):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (103.79514, 2.35, (1.75, 38.7)),  # 1
        (30.85658, 16.40738, None),
        (196.60637, 1.9, (1.651597, 58.55)),
        (44.99592, 7.68165, None),
        (498.04019, 1.9, (1.651597, 58.55)),  # 5
        (84.92209, 2.82816, None),
        (56.13763, 4.39801, (1.92286, 18.9)),
        (126.13711, 3.75466, None),
        (16859.9206, 4.62359, (1.603112, 60.64)),
        (-103.28713, 11.98451, None),  # 10
        (131.16506, 1.5, (1.85478, 24.8)),
        (37.06702, 6.76677, (1.496999, 81.54)),
        (-287.61984, 0.2, None),
        (68.00038, 6.14764, (1.729157, 54.68)),
        (-89.278, d15, None),  # 15
        (-117.13481, 1.0, (1.834807, 42.73)),
        (31.16589, 3.75661, None),
        (-53.87755, 1.0, (1.43875, 94.93)),
        (30.33852, 2.84665, (1.85478, 24.8)),
        (90.35387, d20, None),  # 20
        (INF, 1.27237, None),  # 21: stop
        (40.99171, 3.73439, (1.583126, 59.38)),
        (-1409.31036, d23, None),
        (37.59129, 1.15, (2.001, 29.13)),
        (22.79043, 0.2, None),  # 25
        (22.54349, 5.9439, (1.48749, 70.23)),
        (-66.37511, d27, None),
        (-753.03792, 1.15, (1.95375, 32.32)),
        (33.38156, 2.8412, (1.95906, 17.47)),
        (72.84342, d30, None),  # 30
        (-1225.06503, 4.3028, (1.496999, 81.54)),
        (-41.3342, d32, None),
        (70.54836, 4.5191, (1.496999, 81.54)),
        (-157.46993, 1.0, None),
        (-355.37534, 4.89312, (1.496999, 81.54)),  # 35
        (-37.46084, 1.3, (2.001, 29.13)),
        (-125.74633, 46.01, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11768348B2/example-16")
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

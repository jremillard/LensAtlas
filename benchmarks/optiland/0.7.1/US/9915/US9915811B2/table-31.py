"""US9915811B2/table-31: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.2, 23.915, 4.86, 22.782, 65.9128),
    2: (35.0, 4.6, 38.8, 14.684, 9.856, 15.198, 73.497638),
    3: (43.87, 4.6, 32.2, 7.308, 17.084, 5.82, 82.875631),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.782e-06, -1.128e-10, 2.056e-13, -1.99e-15),
    29: (0.0, -3.454e-06, 9.235e-10, -1.297e-12, 3.435e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (67.727, 2.45, (1.7725, 49.6)),  # 1
        (27.2, 0.22, (1.52972, 42.7)),
        (23.089, 7.83, None),
        (51.924, 1.65, (1.788, 47.4)),
        (29.458, 9.41, None),  # 5
        (-81.49, 2.2, (1.603, 65.5)),
        (48.108, 5.89, None),
        (53.263, 8.83, (1.56732, 42.8)),
        (-124.7, d9, None),
        (53.667, 3.82, (1.56732, 42.8)),  # 10
        (233.446, 2.18, None),
        (136.379, 1.5, (1.8, 29.9)),
        (28.377, 6.77, (1.58144, 40.7)),
        (-144.954, 6.288, None),
        (80.815, 3.55, (1.497, 81.6)),  # 15
        (-129.303, 1.68, None),
        (INF, d17, None),  # 17: stop
        (-105.215, 1.5, (1.83481, 42.7)),
        (29.032, 4.52, (1.72047, 34.7)),
        (-104.092, 1.27, None),  # 20
        (-185.193, 1.5, (1.834, 37.2)),
        (79.688, 0.83, None),
        (65.796, 2.17, (1.80518, 25.4)),
        (191.711, d24, None),
        (35.493, 5.48, (1.834, 37.2)),  # 25
        (-5000.0, 1.5, (1.8044, 39.6)),
        (21.95, 11.71, (1.497, 81.6)),
        (-55.545, 0.86, None),
        (-3241.954, 0.2, (1.52972, 42.7)),
        (-3241.954, 1.5, (1.834, 37.2)),  # 30
        (34.353, 7.59, (1.48749, 70.2)),
        (-95.291, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-31")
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

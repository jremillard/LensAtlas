"""US9207438B2/example-3: zoom lens, 16 elements, 28.9 to 193.28 mm, f/3.6 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d23, d29
    1: (28.9, 3.6, 36.82, 1.06, 2.86, 26.98, 8.26, 38.0),
    2: (76.87, 5.27, 15.72, 23.02, 4.53, 12.08, 2.6, 66.95),
    3: (193.28, 5.88, 6.39, 48.69, 11.19, 2.52, 1.81, 76.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.32728e-06, 3.19088e-09, -1.82287e-11, 2.42134e-14),
    13: (0.0, 2.54686e-06, -1.85676e-10, -4.01493e-11, 4.1517e-13),
    21: (0.0, 4.17108e-06, -3.87287e-08, 4.75576e-10, -2.00405e-12),
    24: (0.0, -2.4589e-05, 5.88756e-08, -6.1008e-10, 2.33946e-12),
}  # fmt: skip


def rows(d5, d12, d14, d23, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (114.376, 2.0, (1.84666, 23.9)),  # 1
        (67.281, 8.87, (1.497, 81.5)),
        (-9905.006, 0.16, None),
        (61.737, 6.85, (1.603, 65.4)),
        (282.71, d5, None),  # 5
        (1062.76, 0.08, (1.5164, 52.2)),
        (1138.379, 1.6, (1.816, 46.6)),
        (18.89, 6.86, None),
        (-61.304, 1.3, (1.816, 46.6)),
        (116.595, 0.16, None),  # 10
        (38.764, 5.62, (1.84666, 23.9)),
        (-48.808, d12, None),
        (-32.757, 1.0, (1.804, 46.6)),
        (342.032, d14, None),
        (INF, 0.4, None),  # 15: stop
        (62.34, 2.84, (1.6968, 55.5)),
        (-59.066, 0.16, None),
        (26.585, 4.72, (1.497, 81.5)),
        (-33.996, 0.9, (1.84666, 23.9)),
        (-8042.681, 3.35, None),  # 20
        (-116.75, 0.9, (1.8061, 40.9)),
        (23.589, 2.31, (1.84666, 23.9)),
        (70.619, d23, None),
        (86.149, 4.4, (1.58313, 59.4)),
        (-27.204, 8.29, None),  # 25
        (-3162.335, 1.1, (1.883, 40.8)),
        (35.096, 1.28, None),
        (51.894, 2.29, (1.603, 65.4)),
        (360.7, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9207438B2/example-3")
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

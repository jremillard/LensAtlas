"""US10594944B2/embodiment-2: zoom lens, 17 elements, 24.68 to 101.9 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d25, d31
    1: (24.68, 4.12, 41.24, 2.67, 22.86, 2.0, 10.99, 38.5),
    2: (49.9, 4.12, 23.44, 19.61, 10.15, 6.85, 6.14, 48.56),
    3: (101.9, 4.12, 11.99, 36.35, 2.8, 10.58, 2.42, 63.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 8.04111e-06, -2.38439e-08, 7.86059e-12, 1.10211e-13, -1.50875e-16),
    7: (0.0, -3.07786e-08, -7.72062e-08, 8.40874e-10, -8.38088e-12, 1.69016e-14),
    21: (0.0, -8.14003e-06, 3.32447e-09, 1.2839e-10, -4.82709e-13, 2.03584e-15),
    25: (0.0, -8.90655e-06, 6.94539e-09, -3.02307e-11, 1.65876e-13, 0.0),
    26: (0.0, -3.96885e-06, 1.12148e-08, 1.52759e-12, -1.03181e-14, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d25, d31):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (224.088, 1.8, (1.84666, 23.9)),  # 1
        (71.763, 7.85, (1.72916, 54.7)),
        (1901.257, 0.15, None),
        (52.18, 5.79, (1.804, 46.6)),
        (108.146, d5, None),  # 5
        (112.099, 1.6, (1.85135, 40.1)),
        (14.484, 7.31, None),
        (-42.223, 1.1, (1.91082, 35.3)),
        (67.006, 0.25, None),
        (39.222, 4.57, (1.92286, 20.9)),  # 10
        (-44.946, 0.6, None),
        (-33.023, 1.1, (1.883, 40.8)),
        (-166.305, d13, None),
        (INF, 0.2, None),
        (43.28, 4.25, (1.6516, 58.5)),  # 15
        (-516.529, 3.15, None),
        (INF, 0.2, None),  # 17: stop
        (34.987, 1.4, (2.00069, 25.5)),
        (15.316, 8.81, (1.744, 44.8)),
        (162.173, 0.51, None),  # 20
        (38.542, 5.59, (1.58313, 59.4)),
        (-48.678, d22, None),
        (-44.61, 3.41, (1.84666, 23.9)),
        (-16.079, 1.0, (1.76802, 49.2)),
        (34.698, d25, None),  # 25
        (44.647, 1.3, (1.8322, 40.1)),
        (23.373, 10.86, (1.59522, 67.7)),
        (-29.94, 0.2, None),
        (-75.179, 6.88, (1.497, 81.5)),
        (-19.678, 1.6, (2.001, 29.1)),  # 30
        (-40.793, d31, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 0.68, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10594944B2/embodiment-2")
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

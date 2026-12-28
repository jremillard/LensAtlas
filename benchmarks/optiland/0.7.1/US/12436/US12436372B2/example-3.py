"""US12436372B2/example-3: zoom lens, 24 elements, 103 to 291 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d8, d16, d24, d30, d37, d40
    1: (103.0, 2.91, 11.86, 5.53, 77.22, 7.48, 3.71, 3.68, 22.55),
    2: (166.61, 2.91, 7.4, 41.98, 39.38, 7.74, 4.84, 7.39, 18.84),
    3: (291.0, 2.91, 4.25, 78.75, 1.2, 8.01, 5.97, 5.47, 20.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    44: (0.0, -1.6343e-06, -3.85253e-10, 1.42947e-13, -2.55937e-17),
}  # fmt: skip


def rows(d8, d16, d24, d30, d37, d40):
    """Surfaces 1 to 46: radius, thickness, (index, Abbe number)."""
    return [
        (276.211, 10.69, (1.497, 81.5)),  # 1
        (-518.352, 0.5, None),
        (115.331, 12.94, (1.43875, 94.7)),
        (972.244, 10.0, None),
        (2084.057, 2.7, (1.6134, 44.3)),  # 5
        (97.1, 1.0, None),
        (103.768, 10.69, (1.48749, 70.2)),
        (488.045, d8, None),
        (165.489, 2.0, (1.5927, 35.3)),
        (46.079, 8.98, None),  # 10
        (-129.707, 1.8, (1.497, 81.5)),
        (98.898, 0.3, None),
        (71.73, 6.43, (1.85478, 24.8)),
        (1868.0, 3.46, None),
        (-98.768, 1.8, (1.72916, 54.7)),  # 15
        (5343.346, d16, None),
        (110.371, 6.49, (1.497, 81.5)),
        (-239.05, 0.5, None),
        (111.257, 9.72, (1.497, 81.5)),
        (-77.123, 2.0, (1.67003, 47.2)),  # 20
        (-3139.749, 0.5, None),
        (56.291, 7.77, (1.497, 81.5)),
        (1259.545, 2.61, None),
        (INF, d24, None),  # 24: stop
        (-197.808, 1.6, (1.51633, 64.1)),  # 25
        (88.977, 5.71, None),
        (-197.618, 2.92, (1.84666, 23.8)),
        (-95.782, 0.3, None),
        (496.082, 1.6, (1.801, 35)),
        (48.826, d30, None),  # 30
        (69.734, 1.8, (1.8081, 22.8)),
        (43.354, 7.12, (1.59282, 68.6)),
        (-222.407, 0.3, None),
        (90.771, 2.83, (1.883, 40.8)),
        (276.166, 1.5, None),  # 35
        (39.982, 2.69, (1.755, 52.3)),
        (54.702, d37, None),
        (304.669, 3.39, (1.8081, 22.8)),
        (-87.105, 1.5, (1.7859, 44.2)),
        (41.289, d40, None),  # 40
        (99.492, 1.8, (1.497, 81.5)),
        (49.56, 15.59, None),
        (68.599, 11.0, (1.58313, 59.4)),
        (-86.039, 13.62, None),
        (-42.027, 1.8, (1.80518, 25.4)),  # 45
        (-60.096, 31.58, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12436372B2/example-3")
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

"""US12572003B2/example-4: zoom lens, 31 elements, 14.3 to 1286.99 mm, f/2.95 to 6.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d14, d24, d30, d35
    1: (14.3, 2.95, 21.04, 3.81, 345.01, 5.5, 2.96),
    2: (135.66, 2.95, 2.32, 159.26, 145.23, 7.31, 45.47),
    3: (1286.99, 6.77, 0.24, 199.11, 2.0, 9.23, 146.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (14.7809, -4.82145e-06, -1.63377e-09, -7.31291e-13, -1.0425e-15, -2.55286e-18),
    26: (216.39, 3.40866e-07, -7.19151e-12, 1.66846e-14, -7.74881e-18, 2.37323e-21),
    35: (-9698440000000.0, 2.83089e-07, 1.13389e-10, -1.1433e-13, 1.18936e-16, -5.0212e-20),
}  # fmt: skip


def rows(d14, d24, d30, d35):
    """Surfaces 1 to 60: radius, thickness, (index, Abbe number)."""
    return [
        (726.264, 6.0, (1.755, 52.3)),  # 1
        (278.729, 2.23, None),
        (277.824, 28.23, (1.43387, 95.1)),
        (-573.275, 3.81, None),
        (-798.431, 6.0, (1.72916, 54.7)),  # 5
        (468.971, 1.0, None),
        (419.612, 21.72, (1.43387, 95.1)),
        (-598.982, 30.81, None),
        (312.689, 22.46, (1.43387, 95.1)),
        (-1808.073, 0.25, None),  # 10
        (308.097, 13.75, (1.43387, 95.1)),
        (1020.309, 4.52, None),
        (179.222, 12.24, (1.43875, 94.7)),
        (286.822, d14, None),
        (-651.2, 1.4, (1.6993, 51.1)),  # 15
        (35.918, 4.27, None),
        (55.389, 14.46, (1.6131, 44.4)),
        (-32.695, 1.3, (1.59522, 67.7)),
        (40.943, 4.57, None),
        (71.959, 1.3, (1.63858, 55.2)),  # 20
        (46.624, 6.82, (1.673, 38.3)),
        (-1545.6, 2.59, None),
        (-87.208, 1.2, (1.59522, 67.7)),
        (111.316, d24, None),
        (86.468, 9.4, (1.59522, 67.7)),  # 25
        (-1557.577, 5.64, None),
        (110.201, 10.86, (1.43875, 94.9)),
        (-167.754, 0.47, None),
        (-537.418, 2.6, (1.6131, 44.4)),
        (69.114, d30, None),  # 30
        (84.887, 11.56, (1.43875, 94.9)),
        (-142.382, 0.5, None),
        (-544.391, 2.5, (1.6131, 44.4)),
        (244.251, 4.47, (1.59522, 67.7)),
        (INF, d35, None),  # 35
        (INF, 3.16, None),  # 36: stop
        (338.696, 1.4, (1.43875, 94.9)),
        (32.281, 0.5, None),
        (24.995, 4.24, (1.6134, 44.3)),
        (53.451, 4.69, None),  # 40
        (-92.687, 1.4, (1.43875, 94.9)),
        (31.092, 8.62, None),
        (36.989, 6.98, (1.43875, 94.9)),
        (-42.288, 3.44, None),
        (-47.389, 1.6, (2.001, 29.1)),  # 45
        (20.935, 6.98, (1.85478, 24.8)),
        (-101.285, 27.92, None),
        (-4463.147, 8.84, (1.43875, 94.9)),
        (-28.182, 1.47, None),
        (-29.887, 1.8, (1.64, 60.1)),  # 50
        (125.196, 5.88, (1.59522, 67.7)),
        (-49.014, 0.6, None),
        (141.937, 4.44, (1.59551, 39.2)),
        (-61.689, 1.8, (1.95375, 32.3)),
        (-302.355, 1.0, None),  # 55
        (207.498, 6.17, (1.43875, 94.9)),
        (-103.658, 19.65, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 13.29, None),  # 60
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12572003B2/example-4")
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

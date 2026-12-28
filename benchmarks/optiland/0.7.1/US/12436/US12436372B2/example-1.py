"""US12436372B2/example-1: zoom lens, 24 elements, 103 to 292 mm, f/2.9 to 2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d7, d15, d22, d36, d39, d41
    1: (103.0, 2.9, 11.86, 6.68, 77.53, 2.93, 3.63, 8.11, 32.06),
    2: (166.42, 2.91, 7.41, 43.95, 39.27, 3.93, 7.01, 5.49, 31.28),
    3: (292.0, 2.91, 4.24, 81.22, 1.0, 4.93, 3.6, 9.73, 30.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    43: (0.0, -1.36103e-06, -1.88328e-10, 1.14944e-13, -5.8648e-18),
}  # fmt: skip


def rows(d7, d15, d22, d36, d39, d41):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (435.36, 8.41, (1.48749, 70.2)),  # 1
        (-570.557, 1.0, None),
        (144.875, 11.51, (1.43875, 94.7)),
        (3213.208, 8.5, None),
        (113.847, 13.56, (1.497, 81.5)),  # 5
        (-847.524, 2.7, (1.6134, 44.3)),
        (107.418, d7, None),
        (3163.839, 2.0, (1.5927, 35.3)),
        (57.405, 8.36, None),
        (-101.612, 1.8, (1.497, 81.5)),  # 10
        (161.066, 0.3, None),
        (100.36, 6.63, (1.85478, 24.8)),
        (-264.182, 2.39, None),
        (-115.832, 1.8, (1.6968, 55.5)),
        (491.399, d15, None),  # 15
        (249.103, 5.99, (1.497, 81.5)),
        (-128.65, 0.5, None),
        (129.745, 9.76, (1.497, 81.5)),
        (-74.54, 2.0, (1.673, 38.3)),
        (-1333.86, 0.5, None),  # 20
        (54.405, 7.5, (1.497, 81.5)),
        (433.835, d22, None),
        (INF, 10.28, None),  # 23: stop
        (-148.769, 1.6, (1.51633, 64.1)),
        (69.371, 9.58, None),  # 25
        (1901.045, 4.1, (1.85478, 24.8)),
        (-96.905, 2.0, None),
        (5198.592, 1.6, (1.90366, 31.3)),
        (59.212, 3.83, None),
        (70.488, 1.8, (1.8081, 22.8)),  # 30
        (44.138, 6.84, (1.59282, 68.6)),
        (-205.857, 0.3, None),
        (71.584, 2.85, (1.804, 46.5)),
        (163.001, 1.5, None),
        (41.273, 2.29, (1.83481, 42.7)),  # 35
        (51.514, d36, None),
        (224.893, 3.05, (1.8081, 22.8)),
        (-149.874, 1.5, (1.7725, 49.6)),
        (46.152, d39, None),
        (52.87, 1.8, (1.497, 81.5)),  # 40
        (37.091, d41, None),
        (90.301, 9.64, (1.58313, 59.4)),
        (-88.102, 9.39, None),
        (-67.82, 1.6, (1.76182, 26.5)),
        (-155.784, 31.93, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12436372B2/example-1")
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

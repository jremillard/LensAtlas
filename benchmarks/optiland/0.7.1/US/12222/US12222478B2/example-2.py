"""US12222478B2/example-2: zoom lens, 18 elements, 18.562 to 136.429 mm, f/3.56 to 5.72. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d27, d32
    1: (18.562, 3.565, 39.864, 2.566, 29.462, 2.267, 9.761, 38.330844),
    2: (35.21, 4.261, None, 18.23, 16.684, 5.702, 6.327, 47.729943),
    3: (136.429, 5.725, None, 53.226, 3.112, 11.422, 0.607, 64.149409),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.49e-06, -3.19e-08, 1.01e-10, -1.8e-13),
}  # fmt: skip


def rows(d5, d13, d19, d27, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (160.0697, 2.0, (1.80518, 25.45)),  # 1
        (72.859, 6.8, (1.60311, 60.69)),
        (-2257.7964, 0.1, None),
        (65.6857, 4.95, (1.66106, 56.09)),
        (237.7039, d5, None),  # 5
        (170.0015, 0.15, (1.55389, 38.23)),
        (152.1548, 1.2, (1.8061, 40.97)),
        (14.7984, 6.03, None),
        (-50.4031, 1.0, (1.8061, 40.97)),
        (41.8265, 0.43, None),  # 10
        (28.2564, 5.33, (1.84666, 23.78)),
        (-39.959, 1.0, (1.7725, 49.62)),
        (103.3345, d13, None),
        (INF, 0.4, None),  # 14: stop
        (66.9019, 2.93, (1.48749, 70.31)),  # 15
        (-27.8566, 0.1, None),
        (23.3529, 3.85, (1.59319, 67.9)),
        (-23.3445, 1.0, (1.7552, 27.57)),
        (172.4442, d19, None),
        (-28.4617, 1.18, (1.7725, 49.62)),  # 20
        (18.928, 3.0, (1.85026, 32.35)),
        (225.6811, 0.5, None),
        (-62.9665, 2.4, (1.7552, 27.57)),
        (-23.411, 0.43, None),
        (-55.8119, 1.0, (1.8061, 40.97)),  # 25
        (107.8898, 0.8, None),
        (INF, d27, None),
        (259.7339, 4.03, (1.54814, 45.79)),
        (-24.9383, 0.4, None),
        (69.1496, 6.43, (1.48749, 70.31)),  # 30
        (-17.3355, 1.3, (1.90366, 31.27)),
        (-57.9246, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12222478B2/example-2")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

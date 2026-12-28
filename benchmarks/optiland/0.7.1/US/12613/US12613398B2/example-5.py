"""US12613398B2/example-5: zoom lens, 26 elements, 100 to 800 mm, f/4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 32

POSITIONS = {  # focal length, F-number, half field, d15, d20, d24, d27
    1: (100.0, 4.0, 8.42, 1.81, 9.37, 18.01, 43.01),
    2: (280.0, 4.0, 3.03, 28.03, 7.4, 3.11, 33.66),
    3: (800.0, 8.0, 1.06, 38.6, 1.1, 31.74, 0.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    29: (0.0, 1.39379e-06, -9.24305e-11, -1.97617e-13, 2.14074e-16),
}  # fmt: skip


def rows(d15, d20, d24, d27):
    """Surfaces 1 to 46: radius, thickness, (index, Abbe number)."""
    return [
        (180.151, 9.94, (1.48749, 70.2)),  # 1
        (-2315.342, 0.71, None),
        (107.629, 11.07, (1.43387, 95.1)),
        (419.299, 25.7, None),
        (113.127, 3.0, (1.64, 60.1)),  # 5
        (50.61, 15.57, (1.43875, 94.7)),
        (705.891, 3.96, None),
        (-248.4, 3.0, (1.83481, 42.7)),
        (187.367, 7.44, None),
        (107.025, 8.84, (1.43387, 95.1)),  # 10
        (-204.748, 0.71, None),
        (70.689, 5.99, (1.43387, 95.1)),
        (235.262, 0.4, None),
        (88.248, 3.0, (1.6516, 58.5)),
        (63.869, d15, None),  # 15
        (85.901, 1.3, (1.43387, 95.1)),
        (24.731, 4.36, None),
        (180.178, 4.45, (1.673, 38.3)),
        (-42.438, 1.3, (1.618, 63.3)),
        (33.315, d20, None),  # 20
        (27.998, 3.17, (1.6134, 44.3)),
        (75.135, 2.07, None),
        (-70.565, 1.2, (1.72916, 54.7)),
        (137.264, d24, None),
        (-46.061, 1.3, (1.717, 47.9)),  # 25
        (43.113, 3.38, (1.84666, 23.8)),
        (207.732, d27, None),
        (51.804, 7.93, (1.59522, 67.7)),
        (-98.805, 0.1, None),
        (60.13, 7.22, (1.43875, 94.7)),  # 30
        (-84.461, 0.75, None),
        (INF, 0.5, None),  # 32: stop
        (118.777, 6.77, (1.43875, 94.7)),
        (-38.51, 1.3, (1.8061, 40.9)),
        (97.121, 25.02, None),  # 35
        (20.564, 7.63, (1.48749, 70.2)),
        (-48.029, 1.54, None),
        (-35.033, 1.3, (1.6516, 58.5)),
        (22.058, 6.22, (1.50137, 56.4)),
        (-30.039, 0.1, None),  # 40
        (-88.914, 1.3, (1.95375, 32.3)),
        (15.67, 8.83, (1.56732, 42.8)),
        (-22.916, 1.34, None),
        (-19.008, 1.3, (1.883, 40.8)),
        (21.34, 5.69, (1.84666, 23.8)),  # 45
        (-42.108, 51.21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12613398B2/example-5")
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

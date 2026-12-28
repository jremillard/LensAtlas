"""US12572003B2/example-6: zoom lens, 26 elements, 25 to 500 mm, f/2.9 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d15, d24, d27
    1: (25.0, 2.9, 12.41, 6.47, 77.22, 22.68),
    2: (111.8, 2.9, 2.82, 68.17, 10.98, 27.21),
    3: (500.0, 5.0, 0.63, 93.79, 10.62, 1.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    30: (0.0, 8.4256e-08, -9.8353e-10, -1.22888e-12, -1.0868e-15),
}  # fmt: skip


def rows(d15, d24, d27):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (185.821, 7.79, (1.48749, 70.2)),  # 1
        (1166.517, 0.19, None),
        (330.351, 4.0, (1.6968, 55.5)),
        (111.661, 11.44, (1.43875, 94.9)),
        (805.025, 0.14, None),  # 5
        (135.575, 7.21, (1.43387, 95.1)),
        (333.65, 19.85, None),
        (130.051, 6.77, (1.43875, 94.9)),
        (357.802, 2.0, (1.6779, 55.3)),
        (76.721, 1.13, None),  # 10
        (76.22, 13.23, (1.497, 81.5)),
        (2654.533, 2.0, (1.64, 60.1)),
        (231.532, 2.11, None),
        (122.077, 9.15, (1.59522, 67.7)),
        (656.396, d15, None),  # 15
        (297.239, 0.9, (1.75106, 43.1)),
        (22.902, 3.98, None),
        (-1201.004, 5.69, (1.738, 32.3)),
        (-18.272, 0.8, (1.6993, 51.1)),
        (44.545, 0.5, None),  # 20
        (30.116, 3.08, (1.673, 38.3)),
        (155.852, 2.08, None),
        (-40.686, 0.8, (1.7115, 47.4)),
        (-62.384, d24, None),
        (-42.512, 0.8, (1.717, 47.9)),  # 25
        (39.139, 2.49, (1.84666, 23.8)),
        (192.345, d27, None),
        (INF, 0.5, None),  # 28: stop
        (65.981, 7.52, (1.59522, 67.7)),
        (-42.115, 0.09, None),  # 30
        (1154.725, 6.6, (1.43875, 94.7)),
        (-26.504, 0.9, (1.8061, 40.9)),
        (-130.184, 0.15, None),
        (INF, 30.45, None),
        (INF, 3.45, None),  # 35
        (32.676, 7.69, (1.43875, 94.7)),
        (716.447, 12.05, None),
        (87.415, 3.58, (1.43875, 94.7)),
        (-43.098, 1.92, None),
        (-38.367, 2.0, (1.6516, 58.5)),  # 40
        (15.124, 5.52, (1.60342, 38)),
        (22.439, 2.09, None),
        (22.339, 7.03, (1.56732, 42.8)),
        (-53.919, 1.57, None),
        (46.622, 3.6, (1.54072, 47.2)),  # 45
        (-24.93, 0.8, (1.85026, 32.3)),
        (77.632, 5.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 8.94, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12572003B2/example-6")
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

"""US11921268B2/example-6: zoom lens, 25 elements, 22 to 49.02 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d15, d20, d23, d26, d32
    1: (22.0, 2.22, 44.52, 1.0, 0.91, 22.61, 15.83, 26.97),
    2: (31.57, 2.22, 34.42, 26.0, 3.91, 7.95, 12.61, 16.86),
    3: (49.02, 2.22, 23.81, 51.0, 6.91, 3.45, 2.75, 3.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.75456e-06, -7.88537e-10, 3.58279e-13, -1.05495e-16, 1.38342e-20),
    9: (0.0, -1.23102e-06, 1.86865e-10, -4.43859e-14, 5.8997e-18, 0.0),
    28: (0.0, -9.9688e-07, 9.97349e-11, -2.75009e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d20, d23, d26, d32):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (423.225, 2.8, (1.816, 46.6)),  # 1
        (41.87, 12.67, None),
        (110.472, 2.0, (1.6968, 55.5)),
        (55.236, 17.78, None),
        (-73.557, 1.7, (1.51742, 52.4)),  # 5
        (180.662, 2.84, None),
        (149.86, 8.39, (1.85478, 24.8)),
        (-286.429, 2.5, None),
        (102.682, 14.09, (1.53775, 74.7)),
        (-121.491, 5.48, None),  # 10
        (103.826, 2.0, (1.85478, 24.8)),
        (56.784, 16.1, (1.43875, 94.7)),
        (-354.881, 0.2, None),
        (250.06, 13.05, (1.43875, 94.7)),
        (-77.084, d15, None),  # 15
        (-418.447, 1.2, (1.883, 40.8)),
        (46.298, 4.64, None),
        (-773.227, 1.0, (1.59282, 68.6)),
        (56.293, 3.0, (1.72825, 28.5)),
        (113.664, d20, None),  # 20
        (66.079, 3.92, (2.00069, 25.5)),
        (1880.425, 1.1, (1.89286, 20.4)),
        (128.428, d23, None),
        (-189.206, 1.1, (1.713, 53.9)),
        (66.107, 2.44, (1.95375, 32.3)),  # 25
        (100.078, d26, None),
        (INF, 1.5, None),  # 27: stop
        (68.673, 4.42, (1.76385, 48.5)),
        (-6709.012, 0.2, None),
        (136.024, 7.36, (1.6727, 32.1)),  # 30
        (-75.191, 1.1, (1.95375, 32.3)),
        (-1385.262, d32, None),
        (37.707, 7.87, (1.43875, 94.7)),
        (-460.667, 0.2, None),
        (66.204, 1.1, (1.90525, 35)),  # 35
        (24.901, 10.96, (1.53775, 74.7)),
        (-469.207, 0.1, None),
        (39.956, 9.76, (1.85896, 22.7)),
        (-41.264, 1.1, (1.85478, 24.8)),
        (28.108, 7.04, None),  # 40
        (92.241, 8.07, (1.43875, 94.7)),
        (-26.102, 1.1, (1.90525, 35)),
        (-62.117, 41.95, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11921268B2/example-6")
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

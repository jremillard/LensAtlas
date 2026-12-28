"""US12800892B2/example-4: zoom lens, 17 elements, 17.51 to 29.1 mm, f/2.88 to 2.89. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d9, d11, d13, d29
    1: (17.51, 2.88, 45.79, 22.36, 6.29, 5.44, 4.67),
    2: (20.0, 2.88, 43.53, 17.12, 7.66, 4.08, 7.28),
    3: (29.1, 2.89, 35.56, 1.3, 9.16, 2.58, 16.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.61047e-05, 1.1989e-08, -4.59302e-10, 1.71508e-12, -3.77878e-15),
    28: (0.0, 1.75135e-05, 6.78596e-07, -8.10492e-09, 5.66788e-11, -1.89397e-13),
    29: (0.0, 5.685e-05, 5.16256e-07, -3.95802e-09, 2.012e-11, -5.46951e-14),
}  # fmt: skip


def rows(d9, d11, d13, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (69.329, 1.4, (1.95375, 32.3)),  # 1
        (23.558, 5.82, None),
        (78.57, 1.2, (1.48749, 70.2)),
        (21.518, 0.05, (1.53344, 52.7)),
        (18.45, 8.99, None),  # 5
        (-54.735, 1.1, (1.497, 81.6)),
        (136.639, 0.12, None),
        (47.103, 4.83, (1.95375, 32.3)),
        (-146.332, d9, None),
        (49.001, 2.05, (1.7725, 49.6)),  # 10
        (220.527, d11, None),
        (-29.277, 0.85, (1.6223, 53.2)),
        (INF, d13, None),
        (INF, 1.13, None),  # 14: stop
        (85.69, 4.9, (1.497, 81.6)),  # 15
        (-26.257, 0.15, None),
        (35.427, 7.61, (1.497, 81.6)),
        (-19.398, 0.95, (1.83481, 42.7)),
        (-123.444, 4.09, None),
        (-68.817, 2.18, (1.90366, 31.3)),  # 20
        (-28.087, 0.9, (1.6134, 44.3)),
        (120.221, 1.83, None),
        (31.663, 7.03, (1.497, 81.6)),
        (-31.663, 0.25, None),
        (28.484, 6.49, (1.53775, 74.7)),  # 25
        (-33.812, 1.0, (1.83481, 42.7)),
        (28.124, 5.39, None),
        (-16.956, 1.7, (1.58313, 59.4)),
        (-24.111, d29, None),
        (-60.268, 6.63, (1.48749, 70.2)),  # 30
        (-25.904, 10.38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12800892B2/example-4")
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

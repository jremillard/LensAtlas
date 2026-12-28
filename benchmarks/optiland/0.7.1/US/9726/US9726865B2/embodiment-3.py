"""US9726865B2/embodiment-3: zoom lens, 16 elements, 28.78 to 102.35 mm, f/3.6 to 5.7. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (28.78, 3.6, 38.0, 3.0, 20.226, 1.5, 12.694, 44.000002),
    2: (55.0, 4.6, 20.9, 16.932, 7.624, 9.46, 6.174, 58.472088),
    3: (102.35, 5.7, 11.5, 40.962, 1.7, 14.621, 1.964, 75.116705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.368e-06, 2.884e-09, -1.494e-11, 1.467e-13),
    24: (0.0, -4.098e-06, -1.38e-08, 7.233e-10, -5.479e-13),
    25: (0.0, 9.75e-06, 6.033e-09, 2.891e-10, 1.235e-12),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (214.489, 1.5, (1.84666, 23.8)),  # 1
        (109.074, 5.01, (1.59522, 67.7)),
        (-742.721, 0.1, None),
        (46.196, 4.39, (1.58267, 46.4)),
        (68.86, d5, None),  # 5
        (66.225, 0.25, (1.52972, 42.7)),
        (66.224, 1.1, (1.91082, 35.2)),
        (16.397, 7.02, None),
        (-61.511, 0.82, (1.741, 52.7)),
        (45.418, 0.59, None),  # 10
        (30.795, 4.34, (1.80518, 25.4)),
        (-33.985, 0.51, None),
        (-25.592, 0.8, (1.883, 40.8)),
        (-240.507, d14, None),
        (INF, 2.92, None),  # 15: stop
        (76.632, 5.17, (1.6516, 58.5)),
        (-47.417, 0.1, None),
        (25.212, 1.0, (1.80518, 25.4)),
        (15.5, 5.89, (1.497, 81.6)),
        (-109.942, d20, None),  # 20
        (-49.359, 0.8, (1.72342, 38)),
        (20.047, 2.64, (1.84666, 23.8)),
        (106.89, d23, None),
        (199.948, 5.76, (1.61881, 63.8)),
        (-29.536, 0.1, None),  # 25
        (-339.11, 1.0, (1.66998, 39.3)),
        (17.914, 6.61, (1.53775, 74.7)),
        (135.508, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9726865B2/embodiment-3")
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

"""US8446520B2/embodiment-8: zoom lens, 10 elements, 5.264 to 12.367 mm, f/2.08 to 2.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.264, 2.07513, 45.6219, 23.4665, 4.4715, 4.2446, 4.5276, 0.880652),
    2: (8.0389, 2.35485, None, 9.9195, 4.1353, 4.932, 6.2121, 0.880378),
    3: (12.3667, 2.77604, None, 1.5, 3.0, 6.0621, 8.8993, 0.874265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.96432, 3.86726e-04, -1.20023e-06, 1.44052e-08, -2.31846e-11, 2.49554e-19),
    5: (3.2767, -2.62488e-04, -8.11789e-06, 1.84716e-07, -1.1485e-08, -7.28049e-20),
    10: (-0.152083, -1.97624e-04, 3.78296e-06, -3.31425e-07, 9.40208e-09, 0.0),
    17: (0.0, 3.29937e-05, 2.467e-06, -7.44412e-07, 5.43571e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (50.882, 1.85, (1.8047, 41)),  # 1
        (7.916, 4.841, None),
        (12.749, 2.0, (1.94595, 18)),
        (16.635, d4, None),
        (11.926, 1.632, (1.80359, 40.8)),  # 5
        (81.443, 0.005, (1.56732, 42.8)),
        (81.443, 0.5, (1.8061, 33.3)),
        (14.072, d8, None),
        (INF, 0.3, None),  # 9: stop
        (10.574, 3.0, (1.68863, 52.8)),  # 10
        (-38.116, 0.3, None),
        (11.727, 1.625, (1.83481, 42.7)),
        (-17.692, 0.005, (1.56732, 42.8)),
        (-17.692, 0.894, (1.7552, 27.5)),
        (5.847, d15, None),  # 15
        (20.085, 1.287, (1.60602, 57.4)),
        (-46.855, d17, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446520B2/embodiment-8")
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

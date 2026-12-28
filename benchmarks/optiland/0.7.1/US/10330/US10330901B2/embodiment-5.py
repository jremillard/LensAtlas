"""US10330901B2/embodiment-5: zoom lens, 14 elements, 4.63 to 36.54 mm, f/1.65 to 5. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d23
    1: (4.63, 1.65, 69.2, 51.4, 3.03, 1.78, 7.98),
    2: (9.78, 2.6, 31.5, 32.12, 5.7, 24.86, 1.49),
    3: (36.54, 5.0, 8.28, 3.21, 31.67, 27.8, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.549341, 1.58381e-06, -1.47529e-07, 2.00861e-09, -1.58994e-12),
    11: (0.0, 2.1184e-05, -1.47753e-07, 1.79753e-09, 0.0),
    17: (0.0, 3.2943e-05, -3.13342e-08, 5.11827e-11, 0.0),
    18: (8.98054, -7.24809e-05, -8.37788e-07, -1.15795e-08, 0.0),
}  # fmt: skip


def rows(d8, d16, d20, d23):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (52.718, 1.9, (1.8515, 40.8)),  # 1
        (21.083, 5.13, None),
        (37.849, 1.3, (1.59522, 67.7)),
        (14.759, 10.71, None),
        (-41.995, 1.0, (1.59522, 67.7)),  # 5
        (45.061, 0.11, None),
        (31.431, 2.04, (1.99692, 16.4)),
        (60.008, d8, None),
        (INF, 1.0, None),  # 9: stop
        (24.806, 3.18, (1.85135, 40.1)),  # 10
        (-61.991, 2.84, None),
        (31.41, 1.91, (1.497, 81.5)),
        (-120.951, 0.6, (1.84666, 23.9)),
        (19.07, 0.76, None),
        (35.194, 2.98, (1.497, 81.5)),  # 15
        (-22.12, d16, None),
        (-13.933, 0.5, (1.58313, 59.4)),
        (25.348, 4.44, None),
        (-33.483, 2.67, (1.7725, 49.6)),
        (-15.321, d20, None),  # 20
        (22.455, 4.12, (1.59522, 67.7)),
        (-56.353, 0.7, (1.95906, 17.5)),
        (-110.7, d23, None),
        (21.539, 2.34, (1.59522, 67.7)),
        (1295.953, 0.7, (1.85478, 24.8)),  # 25
        (79.195, 2.92, None),
        (INF, 1.75, (1.51633, 64.1)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10330901B2/embodiment-5")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

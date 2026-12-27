"""US9195032B2/example-1: zoom lens, 8 elements, 4.7 to 18.06 mm, f/2.05 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (4.7, 2.05, 41.39, 18.2, 3.95, 2.78, 1.47),
    2: (9.12, 3.24, None, 10.25, 1.21, 14.18, 0.74),
    3: (18.06, 4.8, None, 1.1, 3.45, 21.33, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.58944e-04, 3.91965e-06, -7.18057e-08, 4.25832e-10),
    2: (-0.263, -4.46951e-04, 2.60829e-06, -9.25769e-08, 0.0),
    8: (-0.011, -6.45266e-05, 1.49707e-07, 9.85869e-09, 0.0),
    9: (0.0, 1.48007e-04, 1.88272e-07, 2.47339e-08, 0.0),
    18: (0.0, 2.04507e-03, -5.5076e-05, 7.16731e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-43.526, 0.7, (1.8061, 40.92)),  # 1
        (7.498, 2.23, None),
        (INF, 9.8, (1.83481, 42.71)),
        (INF, 0.2, None),
        (27.031, 1.45, (1.92286, 18.9)),  # 5
        (81.054, d6, None),
        (INF, 0.5, None),  # 7: stop
        (9.321, 3.5, (1.7432, 49.34)),
        (-98.055, 0.2, None),
        (9.334, 2.22, (1.48749, 70.23)),  # 10
        (46.784, 0.5, (1.80518, 25.42)),
        (6.043, 0.84, None),
        (14.563, 1.46, (1.497, 81.54)),
        (-23.024, d14, None),
        (22.137, 0.7, (1.51633, 64.14)),  # 15
        (7.708, d16, None),
        (38.89, 1.94, (1.58313, 59.38)),
        (-8.453, d18, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9195032B2/example-1")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

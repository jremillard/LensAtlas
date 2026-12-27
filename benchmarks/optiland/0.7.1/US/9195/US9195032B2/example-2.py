"""US9195032B2/example-2: zoom lens, 8 elements, 4.51 to 17.29 mm, f/2.05 to 4.81. Optiland 0.7.1.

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
    1: (4.51, 2.05, 41.925, 18.1, 3.2, 2.46, 1.71),
    2: (8.74, 3.26, None, 10.33, 1.19, 13.22, 0.73),
    3: (17.29, 4.81, None, 1.1, 2.84, 21.03, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.02651e-04, 2.83302e-06, -4.57126e-08, 2.94908e-10),
    2: (-0.394, -3.64706e-04, 5.3967e-07, -4.12932e-08, 0.0),
    8: (-0.279, -8.84624e-05, 3.94663e-07, 0.0, 0.0),
    9: (0.0, 2.79476e-04, -1.38828e-06, 1.48287e-08, 0.0),
    16: (0.0, -1.22727e-04, 8.94531e-06, -5.91601e-07, 0.0),
    17: (0.0, -3.46583e-04, -2.54819e-06, 4.74526e-07, 0.0),
    18: (0.0, 1e-03, -3.17235e-05, 9.68103e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-54.294, 0.7, (1.7432, 49.34)),  # 1
        (6.845, 2.61, None),
        (INF, 9.8, (1.83481, 42.71)),
        (INF, 0.2, None),
        (22.599, 1.43, (1.92286, 18.9)),  # 5
        (45.973, d6, None),
        (INF, 0.5, None),  # 7: stop
        (8.871, 2.98, (1.58313, 59.38)),
        (-23.063, 0.2, None),
        (8.797, 2.16, (1.51633, 64.14)),  # 10
        (17.916, 0.5, (1.84666, 23.78)),
        (6.177, 1.19, None),
        (-787.254, 1.37, (1.497, 81.54)),
        (-11.469, d14, None),
        (24.0, 0.7, (1.51633, 64.14)),  # 15
        (7.134, d16, None),
        (28.124, 2.82, (1.58313, 59.38)),
        (-9.074, d18, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9195032B2/example-2")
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

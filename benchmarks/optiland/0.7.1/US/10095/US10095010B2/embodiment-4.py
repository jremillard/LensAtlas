"""US10095010B2/embodiment-4: zoom lens, 17 elements, 10 to 120 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d22, d25
    1: (10.0, 2.8, 32.17, 0.86, 40.38, 10.39, 1.35, 16.22),
    2: (73.07, 4.36, 5.78, 33.68, 7.56, 2.1, 10.36, 15.49),
    3: (120.0, 4.5, 3.53, 39.7, 1.54, 1.88, 12.18, 13.89),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.246057, -4.69144e-06, -4.51637e-08, 6.16198e-10),
    14: (-0.356247, -8.83698e-06, -5.57216e-08, 1.08274e-10),
    18: (0.73659, -5.33833e-05, -7.60453e-09, -3.80882e-10),
    23: (-518.031, 1.09452e-05, -7.23986e-08, 5.22786e-10),
    27: (13.8843, 2.42121e-05, -7.83006e-08, 7.86833e-10),
}  # fmt: skip


def rows(d5, d12, d13, d22, d25):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (116.966, 1.5, (1.9165, 31.6)),  # 1
        (48.44, 6.88, (1.59522, 67.7)),
        (-349.456, 0.16, None),
        (46.108, 4.78, (1.59522, 67.7)),
        (330.108, d5, None),  # 5
        (41.904, 1.0, (1.85135, 40.1)),
        (15.01, 4.91, None),
        (-27.537, 0.75, (1.59522, 67.7)),
        (19.154, 2.8, (1.95906, 17.5)),
        (53.022, 2.6, None),  # 10
        (-18.512, 0.7, (1.6968, 55.5)),
        (-36.45, d12, None),
        (INF, d13, None),  # 13: stop
        (16.949, 4.64, (1.59349, 67)),
        (-118.473, 3.51, None),  # 15
        (75.509, 1.0, (1.738, 32.3)),
        (16.049, 1.01, None),
        (18.064, 3.04, (1.59349, 67)),
        (-79.933, 0.31, None),
        (34.055, 2.96, (1.497, 81.5)),  # 20
        (-16.71, 0.94, (1.65412, 39.7)),
        (-36.147, d22, None),
        (-403.662, 2.2, (1.95906, 17.5)),
        (-30.092, 0.7, (1.883, 40.8)),
        (14.513, d25, None),  # 25
        (-74.834, 2.2, (1.43875, 94.9)),
        (-52.445, 0.19, None),
        (16.043, 6.09, (1.43875, 94.9)),
        (-42.115, 0.74, (1.89286, 20.4)),
        (-56.899, 5.0, None),  # 30
        (INF, 2.35, (1.51633, 64.1)),
        (INF, 3.43, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095010B2/embodiment-4")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US9250426B2/example-1: zoom lens, 17 elements, 4.28 to 168.9 mm, f/1.65 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d15, d23, d28
    1: (4.28, 1.65, 35.05, 0.65, 29.6, 8.28, 3.62),
    2: (62.64, 5.13, 2.74, 26.53, 3.73, 3.0, 8.9),
    3: (168.9, 5.6, 1.02, 30.06, 0.2, 11.41, 0.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -4.38453e-05, -2.40441e-07, 2.40506e-10, -1.16249e-11),
    19: (0.0, 8.67343e-06, -1.80311e-07, 0.0, 0.0),
    24: (0.0, -1.13076e-04, -4.92731e-07, 1.22044e-08, 4.38368e-11),
}  # fmt: skip


def rows(d7, d15, d23, d28):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (65.262, 1.3, (1.85478, 24.8)),  # 1
        (39.039, 5.29, (1.497, 81.5)),
        (880.122, 0.1, None),
        (41.278, 3.36, (1.497, 81.5)),
        (152.845, 0.1, None),  # 5
        (28.647, 3.25, (1.58694, 71)),
        (69.803, d7, None),
        (88.111, 0.45, (2.001, 29.1)),
        (6.14, 2.9, None),
        (-18.672, 1.42, (1.95796, 17.3)),  # 10
        (-9.198, 0.4, (2.00102, 29.8)),
        (33.629, 0.1, None),
        (16.312, 2.07, (1.95906, 17.5)),
        (-24.89, 0.4, (2.00455, 29.1)),
        (13419.812, d15, None),  # 15
        (INF, 0.8, None),
        (INF, 1.5, None),  # 17: stop
        (15.18, 3.04, (1.6935, 53.2)),
        (-1969.691, 0.1, None),
        (24.045, 2.01, (1.49672, 81.5)),  # 20
        (441.654, 0.1, None),
        (32.05, 0.6, (1.98036, 21.9)),
        (18.046, d23, None),
        (31.212, 1.22, (1.55332, 71.7)),
        (-98.288, 0.1, None),  # 25
        (16.868, 0.5, (1.95906, 17.5)),
        (12.489, 2.81, (1.497, 81.5)),
        (-24.06, d28, None),
        (-32.61, 0.5, (1.94026, 35.6)),
        (10.653, 2.02, None),  # 30
        (29.525, 1.07, (1.80897, 22.6)),
        (-26.791, 0.5, None),
        (INF, 2.2, (1.516, 64.2)),
        (INF, 3.89, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9250426B2/example-1")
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

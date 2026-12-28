"""US8649105B2/example-4: zoom lens, 12 elements, 5.13 to 5.38 mm, f/3.6 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d22, d25
    1: (5.13, 3.6, 33.31, 0.6, 5.23, 13.56, 10.43, 5.13),
    2: (8.34, 4.3, 24.92, 2.52, 2.82, 8.04, 14.5, 6.58),
    3: (48.74, 5.45, 4.55, 15.42, 0.41, 0.19, 23.94, 4.99),
    4: (32.24, 5.04, 6.85, 13.43, 0.65, 0.96, 18.88, 9.29),
    5: (5.38, 3.7, 32.96, 0.45, 4.75, 12.86, 11.06, 5.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.165329, -1.83577e-05, 0.0, 0.0),
    14: (-2.27427, 1.12081e-04, -9.48568e-07, -6.99943e-08),
    15: (48.0045, -4.22357e-05, 0.0, 0.0),
    19: (28.2756, -2.53664e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d22, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (40.213, 1.0, (1.84666, 23.9)),  # 1
        (20.408, 4.2, (1.60311, 60.6)),
        (218.636, 0.1, None),
        (20.336, 3.0, (1.7725, 49.6)),
        (75.668, d5, None),  # 5
        (5123.699, 0.8, (1.84954, 40.1)),
        (5.9, 3.6, None),
        (-11.868, 0.6, (1.883, 40.8)),
        (44.417, 0.1, None),
        (22.111, 1.8, (1.94595, 18)),  # 10
        (-29.636, d11, None),
        (INF, 8.8, (1.834, 37.2)),
        (INF, d13, None),
        (9.888, 2.3, (1.55332, 71.7)),
        (-82.783, 1.0, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (11.031, 0.7, (1.84666, 23.9)),
        (7.42, 0.7, None),
        (28.087, 2.0, (1.55332, 71.7)),
        (-7.278, 0.6, (1.7725, 49.6)),  # 20
        (-17.809, 0.35, None),
        (INF, d22, None),
        (12.719, 2.2, (1.7725, 49.6)),
        (69.647, 0.7, (1.94595, 18)),
        (29.795, d25, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8649105B2/example-4")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

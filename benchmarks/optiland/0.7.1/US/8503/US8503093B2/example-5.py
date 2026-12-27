"""US8503093B2/example-5: zoom lens, 6 elements, 4.12 to 19.4 mm, f/2.68 to 7.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10
    1: (4.12, 2.68, 40.04, 10.838, 2.91),
    2: (8.94, 4.09, None, 4.059, 7.609),
    3: (19.4, 7.16, None, 0.934, 17.806),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.0284, -4.99236e-04, 1.29842e-05, -7.35509e-06, 3.7711e-07),
    4: (-5.4453, -4.69828e-04, 2.45045e-05, -1.00766e-05, 5.5925e-07),
    6: (-0.9017, -3.92054e-04, 4.86503e-06, -2.76862e-06, 0.0),
    12: (-7.5208, -1.32246e-03, 1.481e-05, 1.77832e-06, -6.60718e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-182.1496, 0.6, (1.6968, 55.52)),  # 1
        (4.3497, 1.15, None),
        (6.5115, 1.65, (1.6074, 27)),
        (14.2205, d4, None),
        (INF, -0.2, None),  # 5: stop
        (5.4468, 1.4, (1.59201, 67.05)),
        (-11.533, 0.1, None),
        (3.7043, 1.45, (1.6968, 55.52)),
        (-17.8839, 0.4, (1.801, 34.96)),
        (2.4415, d10, None),  # 10
        (1000.0, 1.85, (1.5311, 55.91)),
        (-6.9478, 1.542, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.3, None),
        (INF, 0.5, (1.5168, 63.88)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8503093B2/example-5")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

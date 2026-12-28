"""US9958654B2/data-8: zoom lens, 10 elements, 3.09 to 21 mm, f/1.78 to 1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d19
    1: (3.09, 1.78, 27.02, 0.5, 8.1, 2.82, 2.71),
    2: (8.92, 1.85, 10.01, 5.24, 3.35, 1.82, 3.7),
    3: (21.0, 1.85, 4.29, 7.91, 0.69, 3.22, 2.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.49782e-03, -8.20538e-05, 1.24003e-05, -1.32609e-06),
    14: (0.0, 1.36332e-03, -3.89305e-05, 0.0, 0.0),
    17: (0.0, -3.05995e-04, -9.3258e-05, 2.86291e-05, -3.68445e-06),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (37.306, 0.6, (1.95906, 17.5)),  # 1
        (18.24, 2.69, (1.7725, 49.6)),
        (-76.515, 0.15, None),
        (9.452, 1.94, (1.7725, 49.6)),
        (16.423, d5, None),  # 5
        (16.752, 0.35, (1.91082, 35.3)),
        (4.302, 1.95, None),
        (-7.229, 0.3, (1.7725, 49.6)),
        (5.988, 0.55, None),
        (8.062, 0.96, (1.95906, 17.5)),  # 10
        (113.427, d11, None),
        (INF, 0.0, None),  # 12: stop
        (4.199, 1.83, (1.76802, 49.2)),
        (-14.821, 0.15, None),
        (11.835, 0.35, (1.85478, 24.8)),  # 15
        (3.747, d16, None),
        (8.435, 1.94, (1.76802, 49.2)),
        (-5.344, 0.3, (1.95906, 17.5)),
        (-11.293, d19, None),
        (INF, 0.8, (1.51, 60)),  # 20
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9958654B2/data-8")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

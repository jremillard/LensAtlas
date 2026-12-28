"""US9958654B2/data-1: zoom lens, 10 elements, 2.77 to 13.44 mm, f/1.81 to 1.85. Optiland 0.7.1.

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
    1: (2.77, 1.81, 29.62, 0.67, 7.91, 2.87, 2.0),
    2: (6.71, 1.85, 13.2, 5.25, 3.33, 2.07, 2.8),
    3: (13.44, 1.85, 6.69, 7.83, 0.75, 2.31, 2.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.61689e-03, -1.05853e-04, 1.31876e-05, -1.52375e-06),
    14: (0.0, 1.58816e-03, -4.35039e-05, 0.0, 0.0),
    17: (0.0, -6.18176e-04, 7.13098e-05, -2.67476e-05, 1.87492e-06),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (63.353, 0.6, (1.95906, 17.5)),  # 1
        (19.639, 2.98, (1.7725, 49.6)),
        (-54.834, 0.15, None),
        (10.377, 1.71, (1.91082, 35.3)),
        (18.634, d5, None),  # 5
        (30.803, 0.35, (1.91082, 35.3)),
        (4.155, 1.95, None),
        (-6.528, 0.3, (1.804, 46.6)),
        (13.26, 0.75, None),
        (16.748, 1.12, (1.95906, 17.5)),  # 10
        (-23.5, d11, None),
        (INF, 0.0, None),  # 12: stop
        (3.925, 1.56, (1.76802, 49.2)),
        (-15.383, 0.15, None),
        (10.215, 0.35, (1.85478, 24.8)),  # 15
        (3.474, d16, None),
        (8.435, 2.11, (1.76802, 49.2)),
        (-4.41, 0.3, (1.95906, 17.5)),
        (-10.04, d19, None),
        (INF, 0.8, (1.51, 60)),  # 20
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9958654B2/data-1")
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

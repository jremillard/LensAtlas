"""US11789247B2/example-3: zoom lens, 9 elements, 6 to 12.57 mm, f/2.06 to 4.12. Optiland 0.7.1.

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
    1: (6.0, 2.06, 46.45, 13.68, 2.46, 3.29, 3.8),
    2: (9.07, 3.5, 39.27, 6.38, 4.27, 6.26, 3.45),
    3: (12.57, 4.12, 32.11, 2.23, 6.22, 9.05, 3.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.22721e-04, 1.20429e-06, -8.66153e-09, 2.42431e-11, 0.0),
    2: (-1.24102, 1.85134e-04, -6.1969e-07, 5.26362e-08, -6.70983e-10, 2.05427e-12),
    8: (0.0, 7.91374e-07, 2.32034e-06, -4.76346e-08, 2.49179e-09, 0.0),
    9: (0.0, 2.35429e-04, 3.52727e-06, -1.07827e-07, 6.3926e-09, 0.0),
    16: (0.0, 1.5724e-04, -1.16117e-06, -3.93052e-11, 1.65927e-09, -5.36031e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (25.258, 0.95, (1.88202, 37.2)),  # 1
        (6.566, 5.77, None),
        (-19.525, 0.6, (1.497, 81.5)),
        (20.269, 1.03, None),
        (24.493, 2.06, (2.00069, 25.5)),  # 5
        (-547.446, d6, None),
        (INF, 0.5, None),  # 7: stop
        (10.247, 4.34, (1.76802, 49.2)),
        (-41.304, 2.51, None),
        (-32.219, 0.4, (1.90366, 31.3)),  # 10
        (7.557, 4.11, (1.497, 81.5)),
        (-21.857, 0.12, None),
        (33.13, 2.18, (1.59282, 68.6)),
        (-13.578, d14, None),
        (-255.67, 0.5, (1.85135, 40.1)),  # 15
        (18.584, d16, None),
        (36.75, 2.93, (1.72916, 54.7)),
        (-31.544, d18, None),
        (INF, 0.59, (1.51633, 64.1)),
        (INF, 0.71, None),  # 20
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11789247B2/example-3")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

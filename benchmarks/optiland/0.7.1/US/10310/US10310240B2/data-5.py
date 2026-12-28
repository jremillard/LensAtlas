"""US10310240B2/data-5: zoom lens, 10 elements, 3.82 to 19.07 mm, f/1.65 to 3.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d2, d10, d16, d18
    1: (3.82, 1.65, 60.2, 0.6, 39.13, 2.29, 2.7),
    2: (11.61, 2.59, 20.9, 20.18, 10.36, 6.09, 8.1),
    3: (19.07, 3.68, 12.9, 18.06, 3.99, 8.87, 13.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.188582, -5.62415e-05, 1.97132e-07, -7.99231e-10, 5.49056e-11),
    12: (0.0, 1.09531e-04, 3.87115e-07, 4.10847e-10, 8.94648e-11),
    16: (1.66483, 9.63946e-05, -4.21155e-07, 2.03346e-08, -2.2322e-10),
}  # fmt: skip


def rows(d2, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (26.77, 2.94, (1.6968, 55.5)),  # 1
        (30.156, d2, None),
        (27.114, 1.2, (1.8515, 40.8)),
        (11.673, 7.1, None),
        (99.479, 0.9, (1.83481, 42.7)),  # 5
        (13.621, 5.06, None),
        (-25.778, 0.8, (1.59522, 67.7)),
        (184.779, 0.5, None),
        (30.36, 1.84, (1.95906, 17.5)),
        (136.42, d10, None),  # 10
        (12.606, 5.16, (1.55332, 71.7)),
        (-42.128, 2.56, None),
        (INF, 1.0, None),  # 13: stop
        (14.863, 0.5, (2.00069, 25.5)),
        (8.67, 3.91, (1.4971, 81.6)),  # 15
        (-17.442, d16, None),
        (-114.952, 0.5, (1.60311, 60.6)),
        (7.894, d18, None),
        (19.095, 3.23, (1.497, 81.5)),
        (-17.8, 4.74, None),  # 20
        (INF, 1.99, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310240B2/data-5")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

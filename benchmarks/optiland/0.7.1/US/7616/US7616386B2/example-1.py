"""US7616386B2/example-1: zoom lens, 11 elements, 5 to 48.3 mm, f/1.85 to 3.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (5.0, 1.85, 27.83, 0.7, 16.47378, 4.31536, 5.25699),
    2: (20.3823, 2.7, 7.38, 12.12237, 5.05141, 2.39985, 7.17251),
    3: (48.2999, 3.01, 3.13, 16.13564, 1.03814, 7.2732, 2.29916),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.274483, -1.79594e-04, -2.82547e-06),
    17: (-2.26672, 1e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (44.94323, 1.1, (1.92286, 20.9)),  # 1
        (24.87922, 3.4, (1.83, 59)),
        (-311.66846, 0.17, None),
        (16.91453, 2.1, (1.651597, 58.6)),
        (29.24701, d5, None),  # 5
        (63.67081, 0.7, (1.882997, 40.8)),
        (5.89294, 2.25, None),
        (-21.44479, 0.6, (1.603112, 60.6)),
        (11.64233, 0.75, None),
        (10.52093, 1.3, (1.92286, 18.9)),  # 10
        (28.99573, d11, None),
        (8.44269, 2.2, (1.6935, 53.2)),
        (45.79602, 1.3, None),
        (INF, 2.2, None),  # 14: stop
        (97.99307, 0.6, (1.761821, 26.5)),  # 15
        (8.3741, 0.3, None),
        (12.47224, 1.75, (1.583126, 59.4)),
        (-27.34674, d18, None),
        (12.29636, 2.7, (1.772499, 49.6)),
        (-12.20927, 0.6, (1.84666, 23.9)),  # 20
        (-60.76956, d21, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.71844, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7616386B2/example-1")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

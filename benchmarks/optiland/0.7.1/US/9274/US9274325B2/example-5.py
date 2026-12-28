"""US9274325B2/example-5: zoom lens, 17 elements, 56.6 to 195 mm, f/4.44 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d29
    1: (56.6, 4.44, 13.57, 1.36, 16.08, 2.0, 15.0),
    2: (136.0, 5.73, 5.74, 25.98, 5.54, 2.29, 29.95),
    3: (195.0, 6.45, 4.01, 32.73, 0.8, 2.1, 38.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -6.58448e-05, 4.20856e-07, 8.60004e-09, 3.74105e-12, -5.30209e-13),
    18: (0.0, 7.52431e-06, 6.99599e-07, 1.00569e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (47.999, 3.0, (1.51633, 64.1)),  # 1
        (199.205, 0.2, None),
        (79.213, 1.5, (1.804, 46.6)),
        (32.093, 5.2, (1.497, 81.5)),
        (-264.415, d5, None),  # 5
        (-114.148, 0.9, (1.713, 53.9)),
        (17.305, 2.7, (1.84666, 23.8)),
        (45.783, 2.21, None),
        (-37.834, 0.9, (1.834, 37.2)),
        (207.695, d10, None),  # 10
        (22.376, 3.6, (1.8061, 33.3)),
        (-1211.448, 1.9, None),
        (15.765, 5.0, (1.497, 81.5)),
        (-118.529, 0.9, (1.92286, 18.9)),
        (24.712, 2.9, None),  # 15
        (INF, 3.1, None),  # 16: stop
        (81.614, 2.2, (1.854, 40.4)),
        (5000.0, 3.5, None),
        (-1110.863, 0.6, (1.91082, 35.3)),
        (15.81, 1.7, (1.92286, 18.9)),  # 20
        (28.812, 3.0, None),
        (18.361, 2.8, (1.497, 81.5)),
        (-32.586, d23, None),
        (27.025, 2.0, (1.80809, 22.8)),
        (-44.006, 0.6, (2.0033, 28.3)),  # 25
        (17.052, 11.54, None),
        (-22.892, 3.3, (2.001, 29.1)),
        (-13.107, 1.0, (1.60311, 60.6)),
        (-63.93, d29, None),
        (INF, 1.7, (1.544, 60)),  # 30
        (INF, 1.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274325B2/example-5")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

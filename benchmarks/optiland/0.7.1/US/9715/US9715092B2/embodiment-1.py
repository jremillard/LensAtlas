"""US9715092B2/embodiment-1: zoom lens, 10 elements, 1.67 to 8.37 mm, f/1.6 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18
    1: (1.67, 1.6, None, 25.26, 1.5, 1.78),
    2: (2.77, 1.85, None, 13.07, 3.77, 2.64),
    3: (8.37, 3.5, 27.52, 1.5, 8.49, 14.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.138286, -7.49796e-05, -3.15768e-07, 1.88748e-09, 6.26009e-11),
    11: (0.0, 1.22542e-04, -5.62573e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (28.064, 1.1, (1.788, 47.4)),  # 1
        (11.648, 4.71, None),
        (38.228, 0.75, (1.788, 47.4)),
        (7.236, 8.61, None),
        (-19.301, 0.45, (1.755, 52.3)),  # 5
        (18.322, 0.15, None),
        (16.294, 1.66, (1.95906, 17.5)),
        (135.475, d8, None),
        (INF, 1.0, None),  # 9: stop
        (12.509, 6.0, (1.6935, 53.2)),  # 10
        (-43.88, 2.24, None),
        (36.329, 0.4, (1.84666, 23.8)),
        (9.146, 2.92, (1.497, 81.5)),
        (-16.179, 0.15, None),
        (819.957, 1.1, (1.497, 81.5)),  # 15
        (-26.056, d16, None),
        (-40.224, 0.7, (1.7725, 49.6)),
        (184.665, d18, None),
        (15.913, 2.04, (1.497, 81.5)),
        (-36.252, 2.0, None),  # 20
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715092B2/embodiment-1")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

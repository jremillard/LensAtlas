"""US12809138B2/example-11: zoom lens, 11 elements, 14.44 to 29.09 mm, f/4.1 to 6.4. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d18, d20
    1: (14.44, 4.1, 43.41, 16.17, 2.41, 6.75),
    2: (20.17, 5.07, None, 8.48, 3.08, 13.76),
    3: (29.09, 6.4, None, 0.8, 8.46, 16.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.92346e-04, 1.46585e-06, -5.19278e-09),
    4: (0.0, -2.49552e-04, 1.56459e-06, -7.02285e-09),
    19: (0.0, 2.25885e-04, -7.11818e-07, -1.70513e-08),
    20: (0.0, 2.8361e-04, -1.54983e-06, -2.79368e-09),
}  # fmt: skip


def rows(d9, d18, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (620.156, 1.0, (1.8061, 40.9)),  # 1
        (13.951, 3.2, None),
        (31.386, 1.77, (1.5311, 55.9)),
        (16.34, 2.55, None),
        (-2188.375, 1.0, (1.43875, 94.7)),  # 5
        (22.775, 3.74, (1.90043, 37.4)),
        (-107.41, 1.34, None),
        (-53.431, 1.0, (1.43875, 94.7)),
        (-351.116, d9, None),
        (18.205, 2.17, (1.6968, 55.5)),  # 10
        (-182.56, 2.82, None),
        (INF, 0.8, None),  # 12: stop
        (11.712, 2.38, (1.43875, 94.7)),
        (-80.486, 0.31, None),
        (-25.729, 2.0, (1.60342, 38)),  # 15
        (10.136, 1.04, None),
        (20.451, 2.17, (1.43875, 94.7)),
        (-17.817, d18, None),
        (-40.343, 1.5, (1.5311, 55.9)),
        (106.642, d20, None),  # 20
        (-547.596, 5.61, (1.497, 81.5)),
        (-21.883, 13.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12809138B2/example-11")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

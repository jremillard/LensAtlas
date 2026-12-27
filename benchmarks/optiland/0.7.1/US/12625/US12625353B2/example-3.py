"""US12625353B2/example-3: zoom lens, 11 elements, 12.4 to 29.1 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d16, d20
    1: (12.4, 4.1, 47.91, 19.99, 1.66, 2.58),
    2: (18.69, 4.1, None, 10.92, 2.03, 11.29),
    3: (29.1, 4.1, None, 1.84, 5.63, 16.76),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, 2.94393e-04, 7.13003e-07, -1.72892e-08),
    20: (0.0, 3.24911e-04, 1.01599e-06, -1.72183e-08),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (35.706, 1.0, (1.7725, 49.6)),  # 1
        (14.414, 5.2, None),
        (-441.444, 1.0, (1.59282, 68.6)),
        (16.131, 3.3, None),
        (21.292, 3.27, (1.84666, 23.8)),  # 5
        (38.733, d6, None),
        (-260.84, 2.46, (1.48749, 70.2)),
        (-33.213, 2.0, None),
        (INF, 2.0, None),  # 9: stop
        (20.926, 4.64, (1.8515, 40.8)),  # 10
        (-18.671, 0.22, None),
        (-17.428, 0.8, (1.85478, 24.8)),
        (218.347, 4.07, None),
        (28.492, 1.0, (1.72916, 54.7)),
        (9.356, 5.18, (1.497, 81.5)),  # 15
        (-24.952, d16, None),
        (-22.72, 0.8, (1.57099, 50.8)),
        (148.402, 1.72, None),
        (-23.196, 2.0, (1.5311, 55.9)),
        (-30.564, d20, None),  # 20
        (-120.0, 4.34, (1.7725, 49.6)),
        (-27.692, 12.79, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12625353B2/example-3")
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

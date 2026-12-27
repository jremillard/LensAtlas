"""US12625353B2/example-4: zoom lens, 10 elements, 14.41 to 29.1 mm, f/4.1 to 6.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (14.41, 4.1, 43.63, 18.51, 1.85, 25.0),
    2: (20.14, 5.05, None, 9.99, 1.0, 34.37),
    3: (29.1, 6.33, None, 1.47, 5.8, 38.09),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.18307e-04, -1.14848e-06, -2.66019e-10),
    4: (0.0, 5.70551e-05, -1.50977e-06, 0.0),
    18: (0.0, -1.8666e-04, -6.94419e-07, -3.40874e-08),
    19: (0.0, -2.06765e-04, -6.51244e-07, -2.70431e-08),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (82.262, 1.0, (1.72916, 54.7)),  # 1
        (9.985, 5.4, None),
        (-35.385, 2.5, (1.5311, 55.9)),
        (-755.464, 2.44, None),
        (46.902, 1.64, (1.85478, 24.8)),  # 5
        (488.012, d6, None),
        (-168.032, 2.24, (1.48749, 70.2)),
        (-40.753, 2.0, None),
        (INF, 2.0, None),  # 9: stop
        (19.791, 3.74, (1.6393, 44.9)),  # 10
        (-17.793, 1.0, (1.95375, 32.3)),
        (-76.638, 7.22, None),
        (24.497, 1.0, (1.8515, 40.8)),
        (10.262, 4.36, (1.497, 81.5)),
        (-25.52, d15, None),  # 15
        (36.329, 0.8, (1.6968, 55.5)),
        (14.592, 2.26, None),
        (36.106, 2.6, (1.5311, 55.9)),
        (1223.907, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12625353B2/example-4")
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

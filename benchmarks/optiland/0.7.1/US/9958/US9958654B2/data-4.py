"""US9958654B2/data-4: zoom lens, 10 elements, 3.29 to 15.96 mm, f/1.81 to 1.85. Optiland 0.7.1.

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
    1: (3.29, 1.81, 25.58, 0.89, 7.19, 2.74, 2.51),
    2: (8.02, 1.85, 11.11, 5.04, 3.04, 2.07, 3.18),
    3: (15.96, 1.85, 5.64, 7.38, 0.7, 2.89, 2.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.52327e-03, -5.24695e-05, 2.49217e-06, -5.87029e-07),
    14: (0.0, 1.15533e-03, -3.0211e-05, 0.0, 0.0),
    17: (0.0, -2.97933e-04, 1.6286e-05, -9.39247e-06, 5.61671e-07),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (43.304, 0.6, (1.92286, 18.9)),  # 1
        (17.161, 2.84, (1.6968, 55.5)),
        (-40.758, 0.15, None),
        (8.697, 1.54, (1.83481, 42.7)),
        (14.069, d5, None),  # 5
        (24.514, 0.35, (1.91082, 35.3)),
        (4.414, 1.67, None),
        (-6.187, 0.3, (1.804, 46.6)),
        (9.946, 0.69, None),
        (14.456, 1.72, (1.95906, 17.5)),  # 10
        (-27.501, d11, None),
        (INF, 0.0, None),  # 12: stop
        (4.049, 1.63, (1.76802, 49.2)),
        (-21.633, 0.15, None),
        (8.016, 0.35, (1.85478, 24.8)),  # 15
        (3.391, d16, None),
        (8.435, 2.08, (1.76802, 49.2)),
        (-4.842, 0.3, (1.95906, 17.5)),
        (-11.749, d19, None),
        (INF, 0.8, (1.51, 60)),  # 20
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9958654B2/data-4")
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

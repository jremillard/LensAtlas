"""US10133042B2/data-3: zoom lens, 15 elements, 4.3 to 107.51 mm, f/1.6 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d20, d23
    1: (4.3, 1.6, 32.42, 0.6, 34.6, 7.81, 1.06),
    2: (41.27, 2.3, 4.16, 28.07, 7.12, 2.96, 5.9),
    3: (107.51, 2.8, 1.6, 34.11, 1.09, 5.9, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.560023, -1.74736e-05, 7.47031e-08, 4.61435e-10, 3.61807e-12),
    18: (-10.2773, 4.96465e-05, -1.58566e-08, 0.0, 0.0),
    21: (-2.12509, 9.388e-05, -4.2159e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d20, d23):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (75.072, 1.25, (1.84666, 23.9)),  # 1
        (42.077, 5.16, (1.59522, 67.7)),
        (275.653, 0.1, None),
        (48.62, 3.83, (1.59522, 67.7)),
        (290.06, 0.1, None),  # 5
        (38.246, 2.8, (1.59522, 67.7)),
        (73.11, d7, None),
        (645.649, 0.45, (2.001, 29.1)),
        (7.918, 2.5, None),
        (-24.21, 1.09, (1.92286, 18.9)),  # 10
        (-11.638, 0.4, (2.001, 29.1)),
        (36.437, 0.2, None),
        (17.325, 2.38, (1.92286, 18.9)),
        (-13.083, 0.4, (2.001, 29.1)),
        (-3317.995, d15, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (11.297, 5.24, (1.76802, 49.2)),
        (-62.548, 0.8, None),
        (19.527, 0.55, (2.001, 29.1)),
        (9.075, d20, None),  # 20
        (11.849, 3.34, (1.76802, 49.2)),
        (-15.947, 0.5, (2.10205, 16.8)),
        (-29.341, d23, None),
        (39.717, 0.5, (1.883, 40.8)),
        (8.483, 1.35, None),  # 25
        (INF, 9.5, (1.95375, 32.3)),
        (INF, 0.3, None),
        (11.703, 1.88, (1.51742, 52.4)),
        (-57.267, 4.3, None),
        (INF, 1.44, (1.51633, 64.1)),  # 30
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10133042B2/data-3")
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

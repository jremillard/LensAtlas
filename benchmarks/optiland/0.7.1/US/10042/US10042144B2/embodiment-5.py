"""US10042144B2/embodiment-5: zoom lens, 13 elements, 15.45 to 72.8 mm, f/2.48 to 5.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d17, d20, d22, d24
    1: (15.45, 2.48, 41.36, 0.85, 26.42, 3.0, 3.14, 5.26, 7.0),
    2: (33.94, 3.86, 21.84, 6.52, 8.48, 7.89, 2.5, 3.25, 16.51),
    3: (72.8, 5.09, 10.58, 29.28, 0.4, 10.84, 4.56, 2.5, 24.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.66711e-05, -9.13915e-08, 3.40042e-10, 0.0),
    11: (0.0, 3.7195e-05, -4.77987e-07, 0.0, 0.0),
    16: (0.0, 1.86746e-04, 1.60647e-06, 2.38978e-08, 0.0),
    18: (0.0, -3.87605e-05, 3.91886e-07, -2.34568e-09, 0.0),
    24: (0.0, -2.3664e-05, 1.74635e-07, -1.8112e-09, 9.12312e-12),
}  # fmt: skip


def rows(d3, d9, d17, d20, d22, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (60.618, 1.4, (1.92286, 18.9)),  # 1
        (44.589, 5.6, (1.7725, 49.6)),
        (348.313, d3, None),
        (182.095, 1.1, (1.83481, 42.7)),
        (15.581, 7.85, None),  # 5
        (-45.701, 0.9, (1.72916, 54.7)),
        (125.993, 0.1, None),
        (35.33, 2.8, (1.95906, 17.5)),
        (148.05, d9, None),
        (14.728, 3.5, (1.7433, 49.3)),  # 10
        (28.062, 0.47, None),
        (10.873, 3.0, (1.497, 81.5)),
        (60.677, 0.6, (1.84666, 23.8)),
        (15.166, 1.92, None),
        (18.861, 2.0, (1.55332, 71.7)),  # 15
        (110.482, 1.4, None),
        (INF, d17, None),  # 17: stop
        (-394.854, 0.8, (1.85135, 40.1)),
        (17.895, 1.2, (1.80809, 22.8)),
        (29.636, d20, None),  # 20
        (32.931, 3.8, (1.6968, 55.5)),
        (-23.845, d22, None),
        (-21.112, 1.2, (1.85135, 40.1)),
        (-118.987, d24, None),
        (INF, 1.2, (1.51633, 64.1)),  # 25
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10042144B2/embodiment-5")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

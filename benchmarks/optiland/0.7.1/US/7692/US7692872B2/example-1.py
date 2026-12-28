"""US7692872B2/example-1: zoom lens, 9 elements, 5.13 to 49.07 mm, f/3.4 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d9, d15, d17
    1: (5.13, 3.4, 41.135, 0.44, 15.34, 3.33, 4.45),
    2: (8.78, 4.24, 24.18, 4.59, 10.82, 7.48, 4.03),
    3: (15.8, 4.38, 13.71, 9.75, 7.53, 12.39, 3.43),
    4: (27.99, 5.37, 7.915, 13.95, 4.36, 17.59, 3.59),
    5: (49.07, 5.98, 4.555, 18.8, 1.43, 20.23, 3.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.84837e-05, 1.75124e-06, 8.67014e-10, -5.50599e-11),
    6: (0.872, -1.23406e-04, -1.07153e-06, -2.49932e-07, -2.37832e-09),
    9: (0.0, -3.30543e-04, 5.07824e-07, 6.33144e-08, -1.16455e-08),
    11: (0.0, -6.97366e-04, -1.98689e-07, -5.74122e-07, 2.10931e-07),
    12: (0.0, 5.88288e-04, 7.94116e-06, -3.06457e-07, 2.97377e-07),
    17: (0.0, 9.09058e-05, -1.34306e-06, 2.8353e-08, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (23.7, 0.8, (1.92286, 18.9)),  # 1
        (18.29, 0.29, None),
        (20.285, 2.68, (1.83215, 52.64)),
        (224.814, d4, None),
        (-274063.885, 0.8, (1.83481, 42.71)),  # 5
        (7.042, 2.62, None),
        (-109.853, 2.07, (1.94595, 17.98)),
        (-13.49, 0.8, (1.83481, 42.71)),
        (101.819, d9, None),
        (INF, 0.3, None),  # 10: stop
        (5.36, 2.31, (1.497, 81.54)),
        (-13.893, 0.1, None),
        (6.596, 1.51, (1.7725, 49.6)),
        (8.76, 0.8, (2.00068, 25.47)),
        (3.811, d15, None),  # 15
        (-863.224, 2.67, (1.7433, 49.33)),
        (-12.066, d17, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7692872B2/example-1")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

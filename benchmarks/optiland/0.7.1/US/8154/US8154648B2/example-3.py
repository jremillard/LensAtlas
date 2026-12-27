"""US8154648B2/example-3: zoom lens, 8 elements, 4.86 to 22.48 mm, f/2.86 to 6.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.86, 2.86, 42.25, 16.14, 3.04, 2.66),
    2: (11.73, 4.86, None, 4.68, 10.58, 1.87),
    3: (22.48, 6.02, None, 0.2, 20.84, 2.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.40995e-04, -5.13343e-06, 3.3571e-08, 0.0),
    2: (0.0, -3.33261e-05, -5.81602e-06, -6.03232e-08, 0.0),
    4: (0.0, 9.48874e-05, 1.76986e-06, -4.31922e-08, 0.0),
    5: (0.0, -1.44419e-04, -5.5981e-07, 7.06727e-06, 0.0),
    6: (0.0, 9.35523e-04, 2.05726e-05, 1.32121e-05, 0.0),
    13: (0.0, 7.29618e-05, -1.48545e-04, 7.20359e-06, 1.15579e-10),
    14: (0.0, 1.45067e-03, -1.84082e-04, 6.92278e-06, 4.71448e-08),
    15: (0.0, 2.66399e-03, -3.80171e-04, 1.55021e-05, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-29.659, 0.85, (1.85135, 40.1)),  # 1
        (7.252, 1.94, None),
        (10.47, 1.75, (2.00178, 19.3)),
        (21.675, d4, None),
        (4.836, 1.88, (1.58313, 59.38)),  # 5
        (27.362, 0.1, None),
        (8.675, 1.44, (1.883, 40.76)),
        (27.723, 0.6, (1.84666, 23.78)),
        (4.076, 0.6, None),
        (9.821, 1.09, (1.65412, 39.68)),  # 10
        (-75.537, 0.3, None),
        (INF, d12, None),  # 12: stop
        (-16.273, 1.83, (1.55332, 71.68)),
        (-6.109, d14, None),
        (-7.355, 0.85, (1.5254, 56.25)),  # 15
        (-15.794, 0.3, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8154648B2/example-3")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

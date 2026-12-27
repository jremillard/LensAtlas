"""US8154648B2/example-6: zoom lens, 8 elements, 4.79 to 26.72 mm, f/2.86 to 6.12. Optiland 0.7.1.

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
    1: (4.79, 2.86, 42.89, 19.36, 3.29, 2.82),
    2: (9.85, 4.08, None, 6.97, 6.8, 3.61),
    3: (26.72, 6.12, None, 0.2, 21.94, 2.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 6.33994e-04, -1.09314e-05, 5.62486e-08),
    2: (0.0, -6.33514e-04, 6.19211e-05, -1.45182e-06),
    3: (0.0, -1.56534e-03, 4.77192e-05, -5.32958e-07),
    4: (0.0, -1.1806e-03, 3.31937e-05, -3.42019e-07),
    5: (0.0, -3.80197e-04, 2.27438e-06, -4.02765e-07),
    6: (0.0, -1.05596e-04, 5.81845e-06, -5.19839e-07),
    11: (0.0, 9.91845e-04, 3.99228e-06, 7.492e-06),
    14: (0.0, 3.97998e-04, 8.60846e-06, 4.07634e-07),
    15: (0.0, -6.6966e-03, 2.4583e-04, 0.0),
    16: (0.0, -6.1493e-03, 1.93177e-04, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-75.513, 0.85, (1.85135, 40.1)),  # 1
        (6.575, 1.87, None),
        (8.31, 1.83, (2.00178, 19.3)),
        (13.07, d4, None),
        (5.923, 1.72, (1.58313, 59.38)),  # 5
        (77.755, 0.1, None),
        (7.546, 1.41, (1.883, 40.76)),
        (17.737, 0.6, (1.84666, 23.78)),
        (4.669, 0.7, None),
        (11.982, 0.6, (1.58313, 59.38)),  # 10
        (-263.242, 0.3, None),
        (INF, d12, None),  # 12: stop
        (-8.49, 1.69, (1.58313, 59.38)),
        (-6.138, d14, None),
        (-8.555, 0.85, (1.5254, 56.25)),  # 15
        (-15.738, 0.3, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8154648B2/example-6")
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

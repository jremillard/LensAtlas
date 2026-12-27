"""US7599125B2/example-5: zoom lens, 10 elements, 5.1 to 17.78 mm, f/3.57 to 5.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d19, d21
    1: (5.1, 3.57, 41.35, 0.6, 8.78, 8.14, 2.84, 3.21),
    2: (9.86, 4.63, None, 5.91, 3.48, 5.22, 6.07, 2.91),
    3: (17.78, 5.08, None, 8.77, 0.6, 1.0, 10.3, 2.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.0183e-05, -4.04209e-06, 2.57001e-07, -6.20762e-09),
    6: (0.0, 6.94081e-05, -2.4152e-06, 1.79959e-07, -4.73227e-09),
    7: (0.0, -2.09918e-04, 2.14206e-05, 1.48613e-07, -2.78467e-08),
    8: (0.0, -3.21276e-04, 2.35826e-05, 1.05063e-06, -7.39184e-08),
    13: (0.0, -5.18096e-04, -2.66694e-05, 2.90343e-06, -1.36413e-07),
    14: (0.0, 3.10456e-04, -3.23413e-05, 3.27647e-06, -1.40801e-07),
    21: (0.0, 9.23474e-05, -2.94633e-05, 1.62604e-06, -3.13129e-08),
}  # fmt: skip


def rows(d6, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (4090.718, 0.6, (2.00069, 25.46)),  # 1
        (10.22, 2.18, None),
        (INF, 8.0, (1.84666, 23.78)),
        (INF, 0.2, None),
        (28.231, 2.68, (1.77377, 47.17)),  # 5
        (-12.688, d6, None),
        (-17.66, 0.7, (1.7432, 49.34)),
        (75.241, 0.66, None),
        (-20.564, 1.74, (1.92286, 20.88)),
        (-8.639, 0.6, (1.883, 40.76)),  # 10
        (-79.785, d11, None),
        (INF, d12, None),  # 12: stop
        (7.679, 2.33, (1.497, 81.54)),
        (-15.798, 0.2, None),
        (26.079, 3.17, (1.497, 81.54)),  # 15
        (-13.348, 0.2, None),
        (9.368, 2.01, (1.48749, 70.23)),
        (-53.174, 0.58, (2.0033, 28.27)),
        (4.54, d19, None),
        (16.212, 2.0, (1.52542, 55.78)),  # 20
        (-24.034, d21, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7599125B2/example-5")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

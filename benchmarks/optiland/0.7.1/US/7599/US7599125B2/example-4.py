"""US7599125B2/example-4: zoom lens, 10 elements, 5.08 to 17.7 mm, f/3.57 to 5.09. Optiland 0.7.1.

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
    1: (5.08, 3.57, 41.135, 0.6, 9.05, 7.75, 2.76, 2.85),
    2: (9.37, 3.98, None, 5.62, 4.05, 5.16, 5.36, 2.83),
    3: (17.7, 5.09, None, 9.06, 0.6, 1.0, 9.28, 3.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 3.30509e-06, -5.05697e-06, 3.19905e-07, -7.90084e-09),
    6: (0.0, 6.4677e-05, -3.26766e-06, 2.27854e-07, -5.97274e-09),
    7: (0.0, -2.04372e-04, 2.19114e-05, -6.67656e-08, -1.55429e-08),
    8: (0.0, -3.1425e-04, 2.31616e-05, 4.37604e-07, -3.72953e-08),
    13: (0.0, -2.87575e-04, -1.45256e-05, 1.95189e-06, -6.50435e-08),
    14: (0.0, 3.80915e-04, -1.07738e-05, 1.66012e-06, -4.60116e-08),
    21: (0.0, 3.9878e-05, -2.7656e-05, 1.66259e-06, -3.70991e-08),
}  # fmt: skip


def rows(d6, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (-14705.084, 0.7, (2.00069, 25.46)),  # 1
        (10.212, 2.21, None),
        (INF, 8.0, (1.84666, 23.78)),
        (INF, 0.2, None),
        (27.929, 2.69, (1.76802, 49.24)),  # 5
        (-12.555, d6, None),
        (-14.917, 0.7, (1.8061, 40.92)),
        (218.645, 0.4, None),
        (-35.642, 1.91, (1.92286, 20.88)),
        (-9.232, 0.6, (1.883, 40.76)),  # 10
        (433.819, d11, None),
        (INF, d12, None),  # 12: stop
        (7.465, 2.28, (1.497, 81.54)),
        (-28.835, 0.2, None),
        (23.174, 3.27, (1.497, 81.54)),  # 15
        (-13.702, 0.25, None),
        (7.052, 2.3, (1.48749, 70.23)),
        (-44.558, 0.55, (2.0033, 28.27)),
        (4.23, d19, None),
        (14.974, 2.12, (1.52542, 55.78)),  # 20
        (-22.702, d21, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7599125B2/example-4")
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

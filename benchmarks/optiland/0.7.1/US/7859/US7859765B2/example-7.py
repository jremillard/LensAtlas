"""US7859765B2/example-7: zoom lens, 9 elements, 6.46 to 18.7 mm, f/3.42 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d17, d19
    1: (6.46, 3.42, 34.23, 0.4, 12.74, 9.88, 1.15),
    2: (10.9, 4.41, None, 3.46, 4.99, 10.29, 5.43),
    3: (18.7, 6.0, None, 0.5, 0.6, 11.3, 11.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.235, 1.93221e-04, 3.57769e-06, 3.7756e-07, -1.36353e-08),
    5: (0.0, 4.74769e-04, 4.43554e-07, 9.55336e-07, 0.0),
    6: (0.0, 3.03478e-04, -5.80636e-06, 1.15211e-06, 0.0),
    11: (0.0, -8.91666e-05, 1.03333e-05, -8.97361e-07, 3.17188e-08),
    13: (0.0, 2.27107e-04, 2.64978e-06, 8.96538e-07, 0.0),
    14: (0.0, 9.16289e-04, 2.65625e-06, 3.86325e-06, 3.51954e-09),
    18: (0.0, 3.14352e-04, -1.45033e-05, 4.52807e-06, -2.48295e-07),
}  # fmt: skip


def rows(d6, d11, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.7, (1.90366, 31.32)),  # 1
        (9.474, 1.3, None),
        (INF, 6.1, (1.883, 40.8)),
        (INF, 0.2, None),
        (214.997, 1.37, (1.80139, 45.45)),  # 5
        (-15.441, d6, None),
        (-14.08, 0.7, (1.898, 34.01)),
        (-23.787, 0.3, None),
        (-46.122, 0.7, (1.883, 40.76)),
        (7.919, 1.54, (1.82114, 24.06)),  # 10
        (730.111, d11, None),
        (INF, -0.5, None),  # 12: stop
        (6.342, 2.34, (1.883, 40.8)),
        (8.0, 1.0, None),
        (16.989, 2.66, (1.60738, 56.81)),  # 15
        (-5.076, 0.6, (1.92286, 20.88)),
        (-10.13, d17, None),
        (-4.872, 2.0, (1.497, 81.54)),
        (-7.0, d19, None),
        (INF, 0.4, (1.51633, 64.14)),  # 20
        (INF, 0.35, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7859765B2/example-7")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

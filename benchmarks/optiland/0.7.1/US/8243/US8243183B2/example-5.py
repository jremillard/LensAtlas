"""US8243183B2/example-5: zoom lens, 12 elements, 4.46 to 21.1 mm, f/3.5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d22, d24
    1: (4.46, 3.5, 44.25, 1.42, 7.67, 9.13, 2.7, 2.88),
    2: (10.56, 4.63, None, 7.59, 1.5, 6.48, 6.11, 2.1),
    3: (21.1, 6.0, None, 8.7, 0.4, 0.3, 12.29, 2.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.91695e-05, 1.64604e-06, -1.57695e-08, 0.0),
    6: (0.324, 1.02111e-04, 1.75139e-06, -5.13795e-09, 5.58263e-11),
    7: (0.0, -9.50335e-05, 7.06034e-06, 0.0, 0.0),
    8: (0.0, -2.9646e-04, 9.71749e-06, 0.0, 0.0),
    15: (0.0, -3.39331e-04, -4.21019e-06, 0.0, 0.0),
    16: (0.0, 4.34359e-04, -5.10616e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d22, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (22.828, 0.6, (2.00069, 25.46)),  # 1
        (7.053, 3.55, None),
        (INF, 8.0, (1.84666, 23.78)),
        (INF, 0.2, None),
        (26.834, 3.3, (1.6779, 55.34)),  # 5
        (-10.609, d6, None),
        (-12.51, 0.48, (1.83481, 42.71)),
        (23.582, 0.3, None),
        (18.124, 1.41, (1.92286, 20.88)),
        (-24.393, 0.49, (1.883, 40.76)),  # 10
        (18.115, d11, None),
        (12.797, 0.82, (1.864, 40.58)),
        (13.339, 0.5, None),
        (INF, d14, None),  # 14: stop
        (7.91, 3.1, (1.52542, 55.78)),  # 15
        (-17.311, 0.1, None),
        (24.101, 2.9, (1.497, 81.54)),
        (-6.224, 0.5, (1.67003, 47.23)),
        (-9.959, 0.3, None),
        (7.916, 2.0, (1.497, 81.54)),  # 20
        (-30.034, 0.48, (2.00069, 25.46)),
        (4.478, d22, None),
        (-26.362, 1.8, (1.84666, 23.78)),
        (-9.974, d24, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243183B2/example-5")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

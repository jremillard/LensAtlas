"""US8411378B2/example-6: zoom lens, 9 elements, 6.06 to 23.5 mm, f/1.85 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (6.06, 1.85, 39.305, 32.62, 4.7, 6.3),
    2: (8.5, 2.04, None, 19.68, 6.57, 7.17),
    3: (11.9, 2.34, None, 11.03, 10.38, 7.68),
    4: (16.7, 2.74, None, 4.46, 15.21, 9.06),
    5: (23.5, 3.6, None, 2.22, 28.08, 4.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.932, 5.68534e-05, 1.77166e-07, -5.32735e-09, 1.25988e-11),
    8: (-0.653, 3.98657e-05, 1.08666e-06, 0.0, 0.0),
    9: (0.0, 8.14027e-05, 1.1174e-06, 0.0, 0.0),
    15: (0.0, 1.52141e-05, -7.78466e-07, 0.0, 0.0),
    16: (0.0, -1.29499e-05, 2.77388e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (34.112, 1.3, (1.58313, 59.38)),  # 1
        (12.368, 3.95, None),
        (286.673, 1.2, (1.816, 46.62)),
        (12.508, 3.05, None),
        (18.86, 2.54, (2.00069, 25.46)),  # 5
        (49.543, d6, None),
        (INF, 0.34, None),  # 7: stop
        (14.246, 2.08, (1.7432, 49.34)),
        (110.904, 0.1, None),
        (8.707, 2.65, (1.734, 51.47)),  # 10
        (20.338, 0.8, (1.76182, 26.52)),
        (6.41, 2.05, None),
        (-100.0, 0.7, (1.69895, 30.13)),
        (27.183, 2.47, (1.51633, 64.14)),
        (-13.747, d15, None),  # 15
        (18.255, 2.02, (1.48749, 70.23)),
        (-964.851, d17, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8411378B2/example-6")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

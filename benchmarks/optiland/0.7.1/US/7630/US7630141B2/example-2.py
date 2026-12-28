"""US7630141B2/example-2: zoom lens, 11 elements, 6 to 79.99 mm, f/3.34 to 4.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d22, d24
    1: (6.0, 3.34, 30.9, 0.8, 24.53, 2.16, 2.63, 5.1, 4.987262),
    2: (21.9, 3.84, 9.3, 18.73, 7.94, 2.31, 3.73, 10.13, 4.984775),
    3: (79.99, 4.95, 2.6, 30.24, 1.69, 5.57, 15.27, 1.92, 4.985474),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-2.49846, 2.27368e-04, -6.59585e-07, -9.99386e-08, 3.92484e-09),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (37.4429, 1.1, (1.805181, 25.4)),  # 1
        (24.2372, 3.3, (1.48749, 70.2)),
        (110.4237, 0.2, None),
        (32.7375, 2.5, (1.696797, 55.5)),
        (153.202, d5, None),  # 5
        (26.3687, 0.8, (1.804, 46.6)),
        (6.5704, 3.8934, None),
        (-18.9046, 0.7, (1.603112, 60.6)),
        (26.4998, 0.7, None),
        (13.7742, 1.6, (1.92286, 18.9)),  # 10
        (30.6924, d11, None),
        (INF, 2.2, None),  # 12: stop
        (9.2003, 3.0, (1.583126, 59.4)),
        (-61.1241, 2.4, None),
        (25.9673, 0.7, (1.84666, 23.9)),  # 15
        (8.7391, 0.8, None),
        (25.1623, 2.0, (1.48749, 70.2)),
        (-21.3178, d18, None),
        (38.4933, 1.0, (1.48749, 70.2)),
        (22.0, d20, None),  # 20
        (13.4, 2.0, (1.48749, 70.2)),
        (-175.172, d22, None),
        (INF, 0.8, (1.49831, 65.1)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7630141B2/example-2")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

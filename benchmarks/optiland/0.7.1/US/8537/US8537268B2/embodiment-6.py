"""US8537268B2/embodiment-6: zoom lens, 8 elements, 5.273 to 12.369 mm, f/2.07 to 2.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d7, d13, d15, d17
    1: (5.2727, 2.07103, 45.5554, 20.7225, 4.5957, 4.3931, 3.9273, 0.888766),
    2: (8.0468, 2.41838, None, 9.146, 4.1208, 6.0927, 5.2222, 0.883025),
    3: (12.3694, 2.90068, None, 1.5, 3.0, 8.1267, 7.8234, 0.866163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.40127, 5.54711e-04, -4.64573e-06, 4.83662e-08, -2.33204e-10, 0.0),
    5: (2.31293, -2.7354e-04, -8.7099e-06, 1.94308e-07, -1.17334e-08, 0.0),
    9: (-0.0827368, -2.29106e-04, 6.74133e-06, -6.43867e-07, 1.93663e-08, 0.0),
    15: (0.0, 5.37389e-05, 1.2063e-05, -1.48221e-06, 7.5942e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (180.0, 2.255, (1.68966, 53)),  # 1
        (7.307, 4.745, None),
        (14.169, 2.2, (1.92286, 20.9)),
        (19.406, d4, None),
        (10.553, 1.962, (1.8047, 41)),  # 5
        (-52.0, 0.5, (1.8061, 33.3)),
        (13.373, d7, None),
        (INF, 0.3, None),  # 8: stop
        (10.541, 2.65, (1.68863, 52.8)),
        (-54.85, 0.423, None),  # 10
        (12.818, 1.527, (1.83481, 42.7)),
        (-16.25, 0.4, (1.72825, 28.3)),
        (6.375, d13, None),
        (12.673, 2.4, (1.58332, 59.1)),
        (113.049, d15, None),  # 15
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537268B2/embodiment-6")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US8169711B2/embodiment-2: zoom lens, 11 elements, 4.4 to 68.24 mm, f/2.87 to 5.16. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d22, d24, d26
    1: (4.4, 2.87, 38.4, 0.7, 28.62, 13.4, 4.5, 9.8, 0.991595),
    2: (13.75, 4.03, 15.73, 23.54, 13.8, 1.79, 5.33, 17.35, 0.993966),
    3: (126.0, 6.0, 1.76, 70.65, 1.5, 1.5, 30.67, 10.79, 0.996687),
    4: (5.83, 3.09, 33.62, 5.18, 24.18, 8.97, 5.85, 10.5, 0.998077),
    5: (33.0, 4.78, 6.7, 46.11, 6.14, 1.64, 6.09, 23.84, 1.001715),
    6: (68.24, 5.16, 3.25, 62.26, 2.54, 2.22, 14.53, 22.28, 0.995775),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-1.98557, 1.18348e-04, -4.37232e-07, -2.02908e-09),
    17: (166.321, 2.36275e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (200.339, 1.7, (1.8061, 33.3)),  # 1
        (55.193, 4.8, (1.497, 81.5)),
        (-405.444, 0.2, None),
        (57.441, 3.6, (1.7725, 49.6)),
        (290.583, d5, None),  # 5
        (45.04, 1.0, (1.883, 40.8)),
        (8.549, 3.0, None),
        (46.494, 0.8, (1.883, 40.8)),
        (15.757, 2.4, None),
        (-32.583, 0.7, (1.883, 40.8)),  # 10
        (-203.364, 0.2, None),
        (20.052, 2.2, (1.94595, 18)),
        (139.009, d13, None),
        (INF, 0.0, None),  # 14: stop
        (INF, d15, None),  # 15
        (10.224, 3.0, (1.58313, 59.4)),
        (-110.324, 3.13, None),
        (33.261, 0.7, (1.84666, 23.9)),
        (10.27, 0.5, None),
        (29.207, 2.0, (1.48749, 70.2)),  # 20
        (-19.306, 0.3, None),
        (INF, d22, None),
        (21.83, 2.0, (1.48749, 70.2)),
        (87.057, d24, None),
        (INF, 1.0, (1.51633, 64.1)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8169711B2/embodiment-2")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

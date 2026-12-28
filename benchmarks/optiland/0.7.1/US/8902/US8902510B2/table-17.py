"""US8902510B2/table-17: zoom lens, 9 elements, 5.14 to 14.86 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d17, d21
    1: (5.14, 2.8, 46.2, 21.728, 9.687, 0.528362),
    2: (10.0, 3.7, 25.5, 7.057, 15.505, 0.528259),
    3: (14.86, 4.6, 17.5, 1.988, 21.317, 0.529165),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.621e-05, -1.494e-07, -4.856e-09),
    11: (0.0, -6.786e-05, -9.051e-07, 0.0),
    12: (0.0, 3.234e-04, -5.863e-06, 1.604e-07),
    16: (0.0, 4.793e-04, -1.44e-05, 0.0),
    17: (0.0, 5.626e-04, 2.871e-06, 0.0),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (22.339, 1.64, (1.7725, 49.6)),  # 1
        (14.42, 0.2, (1.52972, 42.7)),
        (11.978, 1.44, None),
        (17.55, 1.2, (1.8042, 46.5)),
        (8.6, 3.86, None),  # 5
        (-447.347, 1.2, (1.7725, 49.6)),
        (12.8, 2.763, None),
        (16.9, 2.529, (1.84666, 23.8)),
        (68.597, d9, None),
        (INF, 1.0, None),  # 10: stop
        (7.991, 5.22, (1.497, 81.6)),
        (-33.33, 0.28, None),
        (14.372, 2.42, (1.497, 81.6)),
        (-16.821, 2.02, (1.834, 37.3)),
        (9.93, 0.39, None),  # 15
        (15.811, 2.29, (1.55332, 71.7)),
        (-20.704, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8902510B2/table-17")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

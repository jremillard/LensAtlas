"""US8902510B2/table-1: zoom lens, 9 elements, 5.14 to 14.83 mm, f/2.8 to 4.6. Optiland 0.7.1.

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
    1: (5.14, 2.8, 46.1, 21.817, 9.026, 0.529799),
    2: (10.01, 3.7, 25.4, 6.354, 14.577, 0.528885),
    3: (14.83, 4.6, 17.5, 1.049, 20.071, 0.528211),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.937e-05, -1.141e-07, -4.468e-09),
    11: (0.0, -8.088e-05, -1.122e-06, 0.0),
    12: (0.0, 3.633e-04, -7.727e-06, 2.257e-07),
    16: (0.0, 6.59e-04, -1.992e-05, 0.0),
    17: (0.0, 7.315e-04, 2.868e-06, 0.0),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (26.218, 1.637, (1.6968, 55.5)),  # 1
        (13.873, 0.177, (1.52972, 42.7)),
        (12.067, 1.0, None),
        (16.556, 1.2, (1.7725, 49.6)),
        (8.739, 3.611, None),  # 5
        (520.355, 1.2, (1.77251, 49.6)),
        (15.115, 4.435, None),
        (20.342, 2.243, (1.84666, 23.8)),
        (56.198, d9, None),
        (INF, 1.0, None),  # 10: stop
        (7.708, 5.8, (1.49842, 76.7)),
        (-34.307, 0.304, None),
        (11.901, 2.747, (1.497, 81.6)),
        (-14.016, 1.0, (1.834, 37.3)),
        (9.4, 0.435, None),  # 15
        (17.216, 2.266, (1.55332, 71.7)),
        (-24.807, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8902510B2/table-1")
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

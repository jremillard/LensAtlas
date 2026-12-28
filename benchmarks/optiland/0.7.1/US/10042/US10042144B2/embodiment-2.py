"""US10042144B2/embodiment-2: zoom lens, 8 elements, 18.1 to 51.8 mm, f/3.67 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d17
    1: (18.1, 3.67, 36.92, 22.95, 7.09, 8.98),
    2: (35.51, 5.32, 20.96, 6.53, 7.0, 19.09),
    3: (51.8, 7.0, 14.71, 1.55, 6.26, 29.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.480469, 2.12585e-05, 1.51789e-07, -7.73775e-10, 5.14417e-12),
    6: (-0.658806, 1.05105e-04, 1.75844e-06, -7.89799e-09, 6.29525e-10),
    13: (0.0, 3.1514e-04, 2.92427e-06, 9.052e-08, 0.0),
    17: (0.0, -2.37683e-05, -1.56665e-07, 2.65842e-09, -3.47758e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (387.771, 2.0, (1.85135, 40.1)),  # 1
        (15.233, 2.8, None),
        (16.835, 2.5, (1.92286, 20.9)),
        (26.188, d4, None),
        (INF, 0.3, None),  # 5: stop
        (9.622, 3.3, (1.58313, 59.4)),
        (34.395, 0.4, None),
        (17.167, 1.9, (1.60311, 60.6)),
        (105.98, 0.8, None),
        (-22.467, 1.1, (1.84666, 23.8)),  # 10
        (54.827, 0.8, None),
        (54.827, 1.7, (1.55332, 71.7)),
        (-23.447, d13, None),
        (-27.978, 2.0, (1.80518, 25.4)),
        (-13.562, 1.5, None),  # 15
        (-10.128, 1.2, (1.76802, 49.2)),
        (-49.739, d17, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10042144B2/embodiment-2")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

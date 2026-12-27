"""US8085477B2/example-6: zoom lens, 7 elements, 5 to 14.334 mm, f/2.82 to 5.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d15
    1: (4.99998, 2.8179, 32.6, 8.59361, 2.6, 2.1, 0.38121),
    2: (8.78989, 3.8485, None, 3.79827, 6.10474, 1.7338, 0.37995),
    3: (14.33392, 5.1499, None, 0.8, 10.32345, 1.97877, 0.37987),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0096, 0.0, 4.395e-05, -9.9585e-07),
    3: (-1.8372, -1.5697e-04, 5.5163e-05, 6.1396e-08),
    5: (-2.3593, 3.7665e-03, 1.8088e-04, 6.46e-05),
    6: (-15.7369, 2.2973e-03, 3.5664e-04, 8.2212e-05),
    11: (0.0, 5.9653e-04, -1.1878e-05, 0.0),
    12: (0.0, -1.7882e-03, 3.1137e-05, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-9.3178, 0.51, (1.48749, 70.23)),  # 1
        (8.3, 0.4693, (1.63494, 23.22)),
        (14.2906, d3, None),
        (INF, -0.2, None),  # 4: stop
        (4.1436, 1.25, (1.76802, 49.24)),  # 5
        (-33.5907, 0.2, None),
        (6.4435, 0.9, (1.883, 40.76)),
        (55.9101, 0.4, (1.84666, 23.78)),
        (2.9099, d9, None),
        (-86.6892, 1.7, (1.8061, 40.92)),  # 10
        (-6.839, d11, None),
        (-10.0, 0.5, (1.52542, 55.78)),
        (-26.0, 0.2, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085477B2/example-6")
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

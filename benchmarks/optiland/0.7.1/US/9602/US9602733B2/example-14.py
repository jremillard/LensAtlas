"""US9602733B2/example-14: zoom lens, 10 elements, 12.62 to 36.34 mm, f/2.86 to 5.17. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (12.62, 2.86, 46.05, 19.87, 1.5, 2.94),
    2: (21.72, 3.78, None, 7.61, 4.1, 8.64),
    3: (36.34, 5.17, None, 0.3, 8.12, 15.89),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 2.33547e-06, -1.51329e-07),
    4: (0.0, -1.61652e-05, -1.76376e-07),
    7: (0.0, -3.83243e-05, 0.0),
    8: (0.0, 6.69603e-06, 1.11614e-07),
    16: (0.0, -1.0194e-04, -6.25158e-07),
    17: (0.0, -3.2103e-05, -1.10392e-06),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (60.0, 0.9, (1.91082, 35.25)),  # 1
        (12.991, 5.25, None),
        (-39.482, 0.8, (1.59201, 67.02)),
        (94.022, 0.52, None),
        (41.845, 2.5, (1.92286, 18.9)),  # 5
        (-1238.605, d6, None),
        (13.943, 2.77, (1.58313, 59.38)),
        (-120.649, 2.0, None),
        (INF, 1.0, None),  # 9: stop
        (15.051, 2.0, (1.66998, 39.27)),  # 10
        (25.0, 1.0, (1.80518, 25.42)),
        (10.003, 1.41, None),
        (17.25, 2.5, (1.8061, 40.92)),
        (-15.568, 1.0, (1.84666, 23.78)),
        (-117.92, d15, None),  # 15
        (46.691, 1.0, (1.85135, 40.1)),
        (14.483, d17, None),
        (-38.544, 3.04, (1.83481, 42.71)),
        (-20.0, 12.34, None),
        (INF, 2.66, (1.51633, 64.14)),  # 20
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9602733B2/example-14")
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

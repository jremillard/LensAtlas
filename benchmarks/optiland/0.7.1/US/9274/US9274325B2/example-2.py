"""US9274325B2/example-2: zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d26, d29
    1: (56.6, 4.5, 13.57, 1.26, 15.4, 2.0, 13.62, 15.0),
    2: (134.0, 5.62, 5.82, 25.98, 4.15, 4.5, 14.42, 25.46),
    3: (195.0, 6.45, 4.01, 33.69, 0.8, 2.0, 14.95, 38.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -8.67657e-05, 7.07999e-07, 1.38044e-08, -1.43378e-10, 4.71377e-13),
    18: (0.0, 2.91715e-05, 1.27287e-06, 9.55264e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d26, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (51.233, 3.32, (1.48749, 70.2)),  # 1
        (568.4, 0.2, None),
        (74.895, 1.5, (1.8061, 40.9)),
        (33.107, 4.65, (1.48749, 70.2)),
        (-688.986, d5, None),  # 5
        (-196.425, 0.9, (1.72, 50.2)),
        (16.602, 2.48, (1.84666, 23.9)),
        (37.983, 2.25, None),
        (-30.704, 0.9, (1.7725, 49.6)),
        (821.26, d10, None),  # 10
        (23.333, 3.55, (1.66672, 48.3)),
        (-106.852, 1.9, None),
        (14.545, 4.91, (1.497, 81.5)),
        (-155.636, 0.8, (1.84666, 23.9)),
        (25.072, 3.3, None),  # 15
        (INF, 2.7, None),  # 16: stop
        (98.001, 2.2, (1.58313, 59.4)),
        (5000.0, 3.5, None),
        (-74.327, 1.5, (1.8061, 33.3)),
        (-18.713, 0.6, (1.6935, 53.2)),  # 20
        (25.53, 3.0, None),
        (18.069, 2.61, (1.48749, 70.2)),
        (-33.595, d23, None),
        (206.259, 0.6, (1.6968, 55.5)),
        (11.588, 1.9, (1.54072, 47.2)),  # 25
        (28.358, d26, None),
        (-32.336, 3.24, (1.762, 40.1)),
        (-14.538, 0.9, (1.51633, 64.1)),
        (-74.423, d29, None),
        (INF, 1.7, (1.544, 60)),  # 30
        (INF, 1.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274325B2/example-2")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

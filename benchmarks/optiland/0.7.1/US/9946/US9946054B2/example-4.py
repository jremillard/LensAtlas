"""US9946054B2/example-4: zoom lens, 16 elements, 3.38 to 274 mm, f/3.5 to 6.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d23, d26, d29
    1: (3.38, 3.5, 40.92, 0.59, 32.52, 15.12, 1.68, 4.53, 9.0),
    2: (30.43, 5.7, 7.26, 51.96, 2.17, 9.21, 12.94, 16.74, 12.67),
    3: (274.0, 6.81, 0.81, 84.48, 0.62, 0.46, 21.62, 20.21, 6.04),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -4.37613e-05, 1.04659e-06, -3.85362e-08),
    18: (0.0, 8.26959e-05, 1.06108e-06, -4.27977e-08),
}  # fmt: skip


def rows(d7, d15, d16, d23, d26, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (80.767, 1.5, (1.8061, 33.3)),  # 1
        (60.513, 1.3, None),
        (81.836, 1.48, (1.883, 40.8)),
        (65.177, 4.6, (1.497, 81.5)),
        (3036.621, 0.05, None),  # 5
        (49.663, 4.7, (1.43875, 94.9)),
        (597.822, d7, None),
        (253.729, 0.69, (1.83481, 42.7)),
        (8.113, 4.4, None),
        (-38.015, 0.55, (1.804, 46.6)),  # 10
        (355.34, 1.6, None),
        (-15.804, 0.55, (1.83481, 42.7)),
        (-58.04, 0.05, None),
        (43.043, 1.71, (1.95906, 17.5)),
        (-52.459, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (10.449, 2.68, (1.55332, 71.7)),
        (-204.427, 2.29, None),
        (26.739, 0.5, (1.7725, 49.6)),
        (9.886, 0.45, None),  # 20
        (12.272, 0.5, (1.80518, 25.4)),
        (8.791, 3.68, (1.497, 81.5)),
        (-19.72, d23, None),
        (-77.639, 0.35, (1.7725, 49.6)),
        (10.497, 1.34, (1.68893, 31.1)),  # 25
        (35.854, d26, None),
        (22.185, 2.8, (1.65844, 50.9)),
        (-16.54, 0.46, (1.95906, 17.5)),
        (-28.438, d29, None),
        (INF, 1.0, (1.51633, 64.1)),  # 30
        (INF, 1.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9946054B2/example-4")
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

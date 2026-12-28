"""US7982967B2/example-1: zoom lens, 12 elements, 4.39 to 26.88 mm, f/2.87 to 4.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d23, d25, d27
    1: (4.39, 2.87, 38.44, 0.7, 39.65, 6.3, 4.73, 3.02, 5.03, 0.998155),
    2: (11.06, 3.61, 19.31, 15.91, 18.17, 1.98, 2.75, 3.08, 13.33, 1.009842),
    3: (125.86, 5.41, 1.76, 60.24, 1.49, 1.48, 9.75, 14.55, 7.53, 1.019535),
    4: (5.4, 3.05, 35.67, 2.51, 32.95, 4.35, 4.2, 2.99, 6.91, 1.011418),
    5: (26.88, 4.07, 8.2, 37.96, 7.2, 4.01, 1.69, 3.88, 19.4, 1.007744),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-1.46351, 7.64334e-05, -4.11645e-08, 5.81605e-10),
    16: (35.9481, 4.87863e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (107.113, 1.7, (1.8061, 33.3)),  # 1
        (48.704, 5.3, (1.497, 81.5)),
        (-623.945, 0.2, None),
        (49.828, 4.0, (1.60311, 60.6)),
        (292.398, d5, None),  # 5
        (93.597, 1.0, (1.883, 40.8)),
        (9.6, 2.6, None),
        (22.25, 0.8, (1.883, 40.8)),
        (12.772, 3.1, None),
        (-36.479, 0.7, (1.883, 40.8)),  # 10
        (141.244, 0.2, None),
        (20.042, 2.0, (1.94595, 18)),
        (141.44, d13, None),
        (INF, d14, None),  # 14: stop
        (9.709, 3.0, (1.58313, 59.4)),  # 15
        (-64.624, 3.0, None),
        (26.584, 0.7, (1.84666, 23.9)),
        (9.029, 0.6, None),
        (21.635, 2.0, (1.48749, 70.2)),
        (-17.535, 0.3, None),  # 20
        (INF, d21, None),
        (-34.124, 1.0, (1.48749, 70.2)),
        (40.936, d23, None),
        (18.546, 2.0, (1.48749, 70.2)),
        (-94.734, d25, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7982967B2/example-1")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

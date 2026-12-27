"""US8023199B2/example-4: zoom lens, 7 elements, 4.49 to 21.56 mm, f/3.5 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.49, 3.5, 45.54, 13.98, 1.31, 3.13),
    2: (9.8, 5.33, None, 5.39, 7.33, 3.04),
    3: (21.56, 6.0, None, 1.5, 20.31, 2.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.72121e-04, -1.32903e-05, 8.19472e-08, 0.0),
    2: (-3.135, 1.3107e-03, 2.72921e-05, -5.3169e-07, -6.96475e-10),
    3: (0.0, -7.72827e-04, 1.65807e-05, -7.50695e-08, 0.0),
    4: (0.0, -5.0067e-04, 7.07748e-06, -5.62963e-08, 0.0),
    6: (-0.145, -6.47506e-04, 3.59886e-05, -7.47112e-06, 7.546e-07),
    7: (0.0, 4.73085e-04, 2.94405e-05, -5.48603e-06, 8.25074e-07),
    14: (0.0, 2.95904e-04, -9.31694e-06, 1.43807e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-38.664, 0.7, (1.85135, 40.1)),  # 1
        (6.31, 1.8, None),
        (8.901, 2.0, (2.0017, 20.6)),
        (16.647, d4, None),
        (INF, 0.3, None),  # 5: stop
        (5.217, 2.0, (1.76802, 49.24)),
        (-16.728, 0.1, None),
        (13.257, 1.75, (1.755, 52.32)),
        (-6.94, 0.6, (1.90366, 31.32)),
        (3.652, 0.6, None),  # 10
        (7.522, 1.1, (1.497, 81.54)),
        (17.611, d12, None),
        (73.671, 1.6, (1.85135, 40.1)),
        (-17.85, d14, None),
        (INF, 0.4, (1.51633, 64.14)),  # 15
        (INF, 0.4, None),
        (INF, 0.4, (1.517, 64.2)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8023199B2/example-4")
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

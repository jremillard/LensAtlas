"""US11789247B2/example-9: zoom lens, 10 elements, 6.76 to 24.77 mm, f/2.88 to 4.12. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18, d20
    1: (6.76, 2.88, 43.79, 22.2, 1.7, 3.51, 4.91, 1.13),
    2: (11.73, 3.5, 32.45, 10.36, 5.16, 5.77, 3.36, 2.68),
    3: (24.77, 4.12, 17.67, 2.0, 11.47, 12.26, 0.5, 5.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.82471e-05, -2.56926e-08, 7.70515e-10, -1.19234e-11, 4.41561e-14),
    2: (0.0, -2.87142e-05, 8.39916e-08, -1.68491e-08, 4.42451e-10, -4.88987e-12),
    7: (0.0, -5.2043e-05, -8.68508e-08, -1.21062e-10, -3.51842e-11, 0.0),
    8: (0.0, 6.36395e-05, -4.627e-08, -2.98057e-09, 2.12547e-11, 0.0),
    16: (0.0, 8.85292e-05, 1.0915e-06, -4.00734e-07, 3.66866e-08, -1.17006e-09),
}  # fmt: skip


def rows(d6, d14, d16, d18, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (76.185, 1.2, (1.75501, 51.2)),  # 1
        (9.263, 6.91, None),
        (-17.67, 0.75, (1.497, 81.5)),
        (-1924.189, 0.1, None),
        (33.538, 1.54, (1.92286, 18.9)),  # 5
        (168.462, d6, None),
        (10.994, 3.17, (1.6935, 53.2)),
        (-237.615, 1.02, None),
        (INF, 1.56, None),  # 9: stop
        (31.539, 0.55, (1.95375, 32.3)),  # 10
        (7.623, 4.03, (1.497, 81.5)),
        (-82.016, 0.1, None),
        (24.898, 2.2, (1.497, 81.5)),
        (-24.594, d14, None),
        (92.58, 0.5, (1.61881, 63.9)),  # 15
        (11.725, d16, None),
        (36.695, 3.13, (1.6968, 55.5)),
        (-22.404, d18, None),
        (-62.805, 0.8, (1.755, 52.3)),
        (64.121, d20, None),  # 20
        (INF, 0.59, (1.51633, 64.1)),
        (INF, 0.71, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11789247B2/example-9")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

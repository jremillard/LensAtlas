"""US8314996B2/embodiment-4: zoom lens, 12 elements, 5.07 to 68.6 mm, f/3.37 to 6.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (5.07, 3.37, 33.33, 1.2, 16.27, 1.9, 4.34, 4.3),
    2: (14.88, 4.32, 14.6, 10.84, 5.1, 1.12, 6.46, 11.46),
    3: (68.6, 6.09, 3.23, 25.8, 0.28, 3.26, 19.6, 6.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.876488, 4.28897e-04, 1.21461e-05, -2.23456e-07, 7.87605e-09),
    12: (-1.3968, 2.0632e-04, 1.68052e-05, 1.9834e-06, -1.05023e-07),
    13: (-122.659, 1.7254e-04, 2.21046e-05, 2.00595e-06, -9.89895e-08),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (40.829, 0.9, (1.84666, 23.9)),  # 1
        (28.443, 2.8, (1.456, 90.3)),
        (-111.369, 0.2, None),
        (28.907, 1.6, (1.60311, 60.6)),
        (74.324, d5, None),  # 5
        (-62.226, 1.03, (1.85135, 40.1)),
        (6.063, 2.28, None),
        (-23.222, 0.6, (1.804, 46.6)),
        (28.259, 0.2, None),
        (12.482, 1.4, (2.14352, 17.8)),  # 10
        (41.723, d11, None),
        (7.73, 1.4, (1.58313, 59.4)),
        (-44.307, 0.92, None),
        (INF, 1.48, None),  # 14: stop
        (14.928, 0.6, (1.94595, 18)),  # 15
        (7.828, 0.51, None),
        (44.931, 1.45, (1.60311, 60.6)),
        (-10.044, d18, None),
        (-20.84, 0.5, (1.48749, 70.2)),
        (39.734, d20, None),  # 20
        (15.54, 2.0, (1.6968, 55.5)),
        (-31.36, 0.6, (1.72825, 28.5)),
        (-2306.962, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.9, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8314996B2/embodiment-4")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

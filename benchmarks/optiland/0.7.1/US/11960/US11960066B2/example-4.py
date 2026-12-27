"""US11960066B2/example-4: zoom lens, 16 elements, 28.84 to 67.79 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d3, d10, d18, d20, d23, d25, d29
    1: (28.84, 2.9, 34.71, 1.0, 27.04, 3.47, 15.58, 1.13, 11.36, 12.51),
    2: (46.89, 2.9, None, 13.89, 12.25, 6.93, 9.0, 2.86, 12.4, 20.74),
    3: (67.79, 2.9, None, 24.42, 5.09, 13.04, 1.27, 1.28, 16.19, 27.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (0.0, -6.72296e-05, 1.9984e-07, -2.01249e-11, -5.49137e-13),
    27: (0.0, -4.73615e-05, 2.37281e-07, -2.89941e-10, 0.0),
}  # fmt: skip


def rows(d3, d10, d18, d20, d23, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (97.752, 2.1, (1.84666, 23.8)),  # 1
        (51.859, 8.31, (1.6968, 55.5)),
        (-479.946, d3, None),
        (126.411, 1.5, (1.6516, 58.5)),
        (20.764, 7.3, None),  # 5
        (-69.567, 1.3, (1.59282, 68.6)),
        (31.197, 6.27, (1.834, 37.2)),
        (-149.658, 2.35, None),
        (-28.416, 1.3, (1.497, 81.5)),
        (-218.301, d10, None),  # 10
        (68.216, 3.82, (1.497, 81.5)),
        (-122.027, 2.0, None),
        (INF, 2.0, None),  # 13: stop
        (71.871, 1.25, (1.8061, 40.9)),
        (38.009, 5.48, (1.497, 81.5)),  # 15
        (-126.656, 0.5, None),
        (48.382, 4.76, (1.59282, 68.6)),
        (-116.174, d18, None),
        (-62.029, 1.3, (1.85025, 30.1)),
        (-158.006, d20, None),  # 20
        (36.456, 1.4, (1.83481, 42.7)),
        (19.142, 7.88, (1.59282, 68.6)),
        (-103.001, d23, None),
        (-839.204, 1.3, (1.618, 63.4)),
        (50.474, d25, None),  # 25
        (-55.814, 2.0, (1.5311, 55.9)),
        (297.774, 0.2, None),
        (52.015, 5.49, (1.497, 81.5)),
        (-870.096, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11960066B2/example-4")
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

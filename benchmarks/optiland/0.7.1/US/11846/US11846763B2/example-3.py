"""US11846763B2/example-3: zoom lens, 26 elements, 30.5 to 585 mm, f/4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d6, d17, d23, d26, d31, d34, d39, d42, d45
    1: (30.5, 4.0, 35.35, 1.2, 95.86, 5.92, 22.44, 2.25, 18.66, 7.65, 2.14, 34.26),
    2: (302.0, 6.76, 4.1, 124.37, 9.66, 19.85, 8.51, 3.6, 27.29, 32.31, 5.39, 72.43),
    3: (585.0, 8.0, 2.12, 145.66, 3.11, 26.23, 2.13, 2.25, 63.88, 22.77, 6.53, 94.33),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, -9.09245e-08, 1.13476e-10, -6.46254e-13),
}  # fmt: skip


def rows(d6, d17, d23, d26, d31, d34, d39, d42, d45):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.8, None),  # 1
        (223.463, 4.0, (1.8061, 33.3)),
        (133.187, 11.47, (1.497, 81.5)),
        (-1959.031, 0.2, None),
        (126.71, 8.05, (1.497, 81.5)),  # 5
        (530.754, d6, None),
        (189.567, 2.4, (1.883, 40.8)),
        (28.256, 11.35, None),
        (-124.138, 2.0, (1.883, 40.8)),
        (122.879, 0.2, None),  # 10
        (64.284, 8.71, (1.84666, 23.8)),
        (-74.483, 0.2, None),
        (-79.39, 2.0, (1.8919, 37.1)),
        (98.962, 0.2, None),
        (70.205, 6.01, (1.6727, 32.1)),  # 15
        (-150.639, 2.0, (1.8919, 37.1)),
        (902.37, d17, None),
        (INF, 1.5, None),  # 18: stop
        (52.534, 4.42, (1.85478, 24.8)),
        (-373.094, 0.2, None),  # 20
        (34.325, 6.56, (1.497, 81.5)),
        (-183.232, 1.82, (1.84666, 23.8)),
        (34.368, d23, None),
        (-93.156, 2.84, (1.65844, 50.9)),
        (-40.085, 1.3, (1.59522, 67.7)),  # 25
        (297.349, d26, None),
        (216.877, 3.68, (1.691, 54.8)),
        (-67.658, 0.2, None),
        (47.104, 6.62, (1.59522, 67.7)),
        (-42.486, 1.5, (1.90366, 31.3)),  # 30
        (-153.552, d31, None),
        (-106.102, 5.07, (1.90366, 31.3)),
        (-24.067, 1.3, (1.8515, 40.8)),
        (73.203, d34, None),
        (327.023, 1.6, (1.84666, 23.8)),  # 35
        (150.439, 3.57, (1.53172, 48.8)),
        (-119.144, 0.2, None),
        (148.328, 3.5, (1.51823, 58.9)),
        (-169.036, d39, None),
        (-145.716, 1.6, (1.834, 37.3)),  # 40
        (41.303, 3.91, (1.74077, 27.8)),
        (119.417, d42, None),
        (136.097, 1.6, (1.90366, 31.3)),
        (49.86, 4.96, (1.74077, 27.8)),
        (-838.454, d45, None),  # 45
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11846763B2/example-3")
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
    # From surface 45, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[44:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

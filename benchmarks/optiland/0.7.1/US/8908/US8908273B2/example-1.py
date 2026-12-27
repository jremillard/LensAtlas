"""US8908273B2/example-1: zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d14, d22, d31
    1: (16.48, 2.884, 54.0, 27.04, 3.17, 12.5, 38.476183),
    2: (24.0, 2.884, None, 11.16, 7.34, 5.84, 48.492294),
    3: (33.95, 2.884, None, 1.8, 10.71, 0.23, 63.23835),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.191e-06, 3.912e-09, -2.338e-12, -3.89e-15, 4.026e-18),
    2: (-0.797, 6.823e-06, -5.387e-09, 1.031e-10, 0.0, 0.0),
    7: (-28.993, 1.022e-05, -3.084e-08, 3.47e-11, 0.0, 0.0),
    18: (3.319, -3.261e-06, 8.254e-10, -5.135e-11, 1.568e-13, 0.0),
    31: (6.218, 1.031e-05, 8.099e-09, -7.692e-12, 1.022e-13, 4.038e-18),
}  # fmt: skip


def rows(d9, d14, d22, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (55.7, 3.0, (1.7669, 46.85)),  # 1
        (14.895, 12.67, None),
        (-116.242, 1.55, (1.883, 40.76)),
        (156.108, 2.36, None),
        (-98.828, 1.5, (1.60172, 53.82)),  # 5
        (74.978, 0.2, (1.55389, 38.09)),
        (69.232, 1.0, None),
        (61.822, 5.25, (1.70021, 28.28)),
        (-86.463, d9, None),
        (52.267, 1.05, (1.84666, 23.78)),  # 10
        (25.362, 5.29, (1.61469, 43.67)),
        (-106.021, 5.34, None),
        (45.989, 4.66, (1.54698, 54.26)),
        (-95.889, d14, None),
        (INF, 1.54, None),  # 15: stop
        (-134.732, 2.16, (1.83241, 24.09)),
        (-42.936, 1.0, (1.87807, 37.28)),
        (46.466, 4.55, None),
        (-27.688, 0.8, (1.883, 40.76)),
        (-86.93, 0.15, None),  # 20
        (138.182, 4.21, (1.84666, 23.78)),
        (-48.202, d22, None),
        (33.276, 8.09, (1.49782, 82.51)),
        (-34.972, 1.1, (1.85364, 41.5)),
        (1185.909, 0.05, None),  # 25
        (52.64, 5.97, (1.49782, 82.51)),
        (-53.87, 0.15, None),
        (47.612, 1.1, (1.883, 40.76)),
        (20.728, 11.77, (1.49782, 82.51)),
        (-42.553, 1.6, (1.883, 40.76)),  # 30
        (-100.578, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908273B2/example-1")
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

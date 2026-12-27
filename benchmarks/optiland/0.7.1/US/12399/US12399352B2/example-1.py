"""US12399352B2/example-1: zoom lens, 13 elements, 18.5 to 53.01 mm, f/4.11 to 6.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d2, d10, d19, d21, d23, d25
    1: (18.5, 4.11, 49.17, 0.63, 27.81, 3.73, 4.59, 5.64, 19.52),
    2: (32.06, 5.27, None, 10.4, 11.33, 2.78, 5.54, 22.49, 17.08),
    3: (53.01, 6.48, None, 25.55, 1.63, 1.22, 7.1, 34.09, 24.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 1.7082e-05, 1.17704e-06, -1.93813e-08, 1.18524e-10),
    23: (0.0, 2.23932e-05, 7.39253e-07, -9.96858e-09, 4.35328e-11),
}  # fmt: skip


def rows(d2, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (65.219, 4.71, (1.62299, 58.1)),  # 1
        (282.412, d2, None),
        (140.41, 1.5, (1.8707, 40.7)),
        (17.508, 4.66, None),
        (43.349, 1.3, (1.7725, 49.6)),  # 5
        (20.537, 6.65, None),
        (-37.386, 1.2, (1.497, 81.6)),
        (53.63, 0.25, None),
        (35.855, 5.36, (1.91082, 35.3)),
        (-78.718, d10, None),  # 10
        (-196.351, 2.9, (1.59282, 68.6)),
        (-46.465, 2.94, None),
        (INF, 0.99, None),  # 13: stop
        (32.882, 3.59, (1.55032, 75.5)),
        (-17.323, 1.0, (1.8042, 46.5)),  # 15
        (-61.956, 3.37, None),
        (28.359, 1.0, (1.8707, 40.7)),
        (13.927, 6.28, (1.5941, 60.5)),
        (-42.827, d19, None),
        (31.004, 1.2, (1.8707, 40.7)),  # 20
        (15.532, d21, None),
        (-48.387, 2.5, (1.5311, 55.9)),
        (-48.784, d23, None),
        (-64.185, 4.54, (1.51742, 52.2)),
        (-34.142, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12399352B2/example-1")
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

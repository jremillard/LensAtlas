"""US8928989B2/example-5: zoom lens, 13 elements, 5.15 to 58.5 mm, f/3.5 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d23, d25, d27, d31
    1: (5.15, 3.5, 33.19, 0.45, 6.9, 14.4, 2.85, 6.6, 7.36, 0.501678),
    2: (25.24, 5.0, 8.73, 11.32, 0.6, 3.46, 13.79, 3.42, 10.53, 0.516529),
    3: (58.5, 6.08, 3.79, 16.31, 0.54, 0.99, 16.27, 9.14, 4.81, 0.51676),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.149123, -9.59483e-05, -2.72499e-06, 3.98916e-08, -3.09588e-09),
    16: (-0.491752, -2.37528e-05, -1.5851e-06, 5.38005e-08, 0.0),
    17: (-247.829, -2.29333e-05, 0.0, 0.0, 0.0),
    21: (6.87148, 5.32093e-05, 1.92409e-06, -6.46807e-08, 1.22441e-09),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (35.843, 0.85, (1.84666, 23.9)),  # 1
        (20.695, 4.1, (1.497, 81.5)),
        (340.774, 0.05, None),
        (21.627, 2.1, (1.7725, 49.6)),
        (95.579, d5, None),  # 5
        (116.727, 0.7, (1.85135, 40.1)),
        (6.544, 3.8, None),
        (-12.399, 0.4, (1.883, 40.8)),
        (48.287, 0.15, None),
        (22.001, 1.75, (1.95906, 17.5)),  # 10
        (-34.573, d11, None),
        (INF, 8.5, (1.8061, 33.3)),
        (INF, 1.0, None),
        (-14.062, 0.5, (1.48749, 70.2)),
        (-25.033, d15, None),  # 15
        (8.378, 1.9, (1.55332, 71.7)),
        (-67.218, 0.8, None),
        (INF, 1.0, None),  # 18: stop
        (10.573, 0.6, (1.90366, 31.3)),
        (6.873, 1.4, None),  # 20
        (23.129, 2.7, (1.58313, 59.4)),
        (-6.057, 0.5, (1.8061, 40.9)),
        (-15.031, d23, None),
        (-33.088, 0.5, (1.53172, 48.8)),
        (33.088, d25, None),  # 25
        (15.811, 2.1, (1.48749, 70.2)),
        (-34.307, d27, None),
        (INF, 0.3, (1.51633, 64.1)),
        (INF, 1.5, None),
        (INF, 0.5, (1.51633, 64.1)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8928989B2/example-5")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

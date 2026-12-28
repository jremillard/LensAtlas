"""US8976271B2/example-2: zoom lens, 18 elements, 15.5 to 82 mm, f/3.63 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d24, d31
    1: (15.5, 3.63, 41.39, 2.46, 21.12, 9.34, 35.54),
    2: (23.51, 4.12, 30.16, 11.06, 14.34, 7.19, 42.93),
    3: (54.07, 5.36, 14.18, 27.14, 5.61, 4.4, 60.27),
    4: (82.0, 5.85, 9.46, 35.19, 2.4, 3.81, 67.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.31871e-05, -7.17135e-08, -3.88476e-11, 8.49129e-13),
    22: (0.0, 1.07044e-06, 1.54939e-07, -4.61739e-09, 4.32218e-11),
    29: (0.0, 2.30287e-05, 8.82248e-09, -7.08911e-11, -9.36706e-14),
}  # fmt: skip


def rows(d5, d15, d24, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (113.657, 1.9, (1.84666, 23.8)),  # 1
        (53.183, 6.88, (1.618, 63.4)),
        (523.832, 0.15, None),
        (46.041, 4.39, (1.804, 46.6)),
        (119.645, d5, None),  # 5
        (120.426, 0.05, (1.5164, 52.2)),
        (65.257, 1.2, (1.883, 40.8)),
        (11.378, 5.8, None),
        (-26.336, 0.9, (1.883, 40.8)),
        (35.376, 0.15, None),  # 10
        (26.235, 5.14, (1.8061, 33.3)),
        (-26.406, 0.81, None),
        (-17.56, 0.9, (1.7725, 49.6)),
        (113.521, 2.48, (1.80518, 25.4)),
        (-32.837, d15, None),  # 15
        (INF, 0.63, None),  # 16: stop
        (28.653, 2.48, (1.62588, 35.7)),
        (-43.758, 0.15, None),
        (57.18, 2.82, (1.497, 81.5)),
        (-21.362, 0.9, (1.84666, 23.8)),  # 20
        (-185.81, 1.69, None),
        (-39.542, 1.1, (1.85135, 40.1)),
        (23.05, 1.97, (1.84666, 23.8)),
        (149.326, d24, None),
        (24.802, 6.39, (1.48749, 70.2)),  # 25
        (-27.011, 0.15, None),
        (54.663, 6.77, (1.48749, 70.2)),
        (-16.385, 1.6, (1.85006, 40.2)),
        (151.303, 1.33, None),
        (-74.814, 3.32, (1.48749, 70.2)),  # 30
        (-26.114, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8976271B2/example-2")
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

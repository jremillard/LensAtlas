"""US10678034B2/example-3: zoom lens, 18 elements, 16.4 to 34 mm, f/2.88 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d21, d24, d32
    1: (16.4, 2.88, 54.0, 25.6, 3.0, 2.0, 12.0, 25.339),
    2: (23.5, 2.85, None, 11.916, 9.806, 5.039, 6.434, 31.627),
    3: (34.0, 2.87, None, 2.0, 18.528, 2.0, 1.2, 44.226),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.93012e-06, -2.42361e-09, -3.50001e-12, 6.82597e-15),
    2: (-1.0, 9.23814e-06, -3.45504e-09, 9.54947e-11, -3.15535e-13),
    3: (0.0, -2.60282e-06, -3.46987e-09, 5.33701e-11, -2.20299e-13),
    24: (0.0, -1.37016e-06, -1.51547e-09, 2.18954e-11, -6.25589e-14),
    32: (0.0, 1.88211e-05, 1.24803e-08, 1.76466e-11, 3.26274e-14),
}  # fmt: skip


def rows(d8, d16, d21, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (168.38636, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 12.168, None),
        (-132.14592, 1.7, (1.7669, 46.9)),
        (134.95206, 1.9, None),
        (-243.29246, 1.7, (1.497, 81.7)),  # 5
        (51.76998, 1.2, None),
        (49.16596, 5.282, (1.7552, 27.6)),
        (-184.55701, d8, None),
        (42.289, 4.491, (1.64769, 33.7)),
        (-283.89703, 0.1, None),  # 10
        (49.70559, 0.999, (1.84666, 23.8)),
        (19.12296, 4.835, (1.60342, 38)),
        (52.76752, 6.085, None),
        (53.11057, 6.255, (1.497, 81.7)),
        (-33.51166, 1.4, (1.84666, 23.8)),  # 15
        (-47.05744, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-39.36811, 1.3, (1.90366, 31.3)),
        (217.23501, 0.099, None),
        (80.07138, 3.361, (1.84666, 23.8)),  # 20
        (-72.96748, d21, None),
        (-75.94681, 1.3, (1.804, 46.6)),
        (32.26272, 3.644, (1.80518, 25.4)),
        (182.89657, d24, None),
        (31.94239, 7.389, (1.497, 81.7)),  # 25
        (-48.60077, 0.1, None),
        (41.92922, 8.209, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (117.62625, 0.518, None),
        (67.34233, 7.882, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (468.65935, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10678034B2/example-3")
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

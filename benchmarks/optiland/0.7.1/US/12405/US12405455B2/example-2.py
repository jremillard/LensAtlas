"""US12405455B2/example-2: zoom lens, 24 elements, 14 to 140 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d12, d19, d22, d24
    1: (14.0, 2.9, 33.45, 1.5, 57.19, 0.99, 1.39),
    2: (43.48, 2.9, 12.01, 38.69, 10.12, 10.68, 1.58),
    3: (140.0, 2.9, 3.78, 58.72, 0.63, 0.97, 0.74),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    12: (0.0, 8.27789e-08, -1.49973e-11, 4.85422e-15, -5.95615e-19, 0.0, 0.0, 0.0),
    19: (1.35528, -6.45504e-06, -5.00746e-09, -1.21703e-10, 4.12728e-12, -6.25642e-14, 4.60921e-16, 1.33684e-18),
    23: (1.9293, -4.90734e-06, 5.95339e-09, -1.41239e-10, 2.19152e-12, -1.73996e-14, 6.52571e-17, -8.36889e-20),
}  # fmt: skip


def rows(d12, d19, d22, d24):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-175.214, 3.5, (1.673, 38.3)),  # 1
        (151.202, 15.58, None),
        (-119.783, 3.61, (1.43387, 95.1)),
        (-112.613, 0.2, None),
        (227.415, 13.96, (1.43387, 95.1)),  # 5
        (-129.184, 9.38, None),
        (162.176, 8.02, (1.43387, 95.1)),
        (-753.576, 0.08, None),
        (125.294, 8.39, (1.43387, 95.1)),
        (-915.044, 0.83, None),  # 10
        (74.473, 8.42, (1.43875, 94.7)),
        (340.725, d12, None),
        (269.294, 1.3, (2.00069, 25.5)),
        (20.44, 6.36, None),
        (-39.72, 1.1, (1.6968, 55.5)),  # 15
        (32.336, 6.99, (1.85478, 24.8)),
        (-29.629, 1.02, None),
        (-23.763, 1.1, (1.72916, 54.7)),
        (-81.231, d19, None),
        (-48.638, 1.3, (1.883, 40.8)),  # 20
        (208.585, 2.06, (1.95906, 17.5)),
        (-213.735, d22, None),
        (73.373, 3.79, (1.72916, 54.7)),
        (-49.264, d24, None),
        (INF, 6.28, None),  # 25: stop
        (-44.725, 3.83, (1.65412, 39.7)),
        (-19.881, 1.2, (1.618, 63.3)),
        (43.01, 2.37, None),
        (33.497, 1.3, (1.963, 24.1)),
        (22.812, 6.38, (1.65412, 39.7)),  # 30
        (-58.802, 15.84, None),
        (71.434, 3.35, (1.95906, 17.5)),
        (103.023, 1.3, (2.001, 29.1)),
        (28.089, 1.4, None),
        (31.13, 9.86, (1.43875, 94.7)),  # 35
        (-22.965, 1.4, (2.001, 29.1)),
        (-74.76, 4.89, (1.497, 81.5)),
        (-38.132, 5.45, None),
        (-83.722, 6.77, (1.5927, 35.3)),
        (-34.63, 5.12, None),  # 40
        (128.652, 5.93, (1.497, 81.5)),
        (-100.375, 5.0, None),
        (INF, 63.04, (1.60859, 46.4)),
        (INF, 8.7, (1.51633, 64.2)),
        (INF, 16.63, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12405455B2/example-2")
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

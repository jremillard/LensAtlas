"""US8213092B2/embodiment-1: zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.27 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16, d18
    1: (4.63, 2.27, 35.48, 30.44, 1.47, 2.16, 3.98),
    2: (18.39, 4.12, 11.9, 4.04, 8.19, 6.59, 9.46),
    3: (34.8, 7.0, 6.35, 1.72, 15.29, 20.6, 4.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (254.808, 3.16526e-05, -2.85365e-07, 1.3946e-09, 6.7612e-12),
    2: (-1.44612, 3.27979e-04, -4.91455e-07, 4.70003e-09, 5.68713e-11),
    6: (0.268863, -7.05822e-05, 7.96025e-09, 6.29756e-08, 1.7798e-09),
    7: (-62.8353, 4.94545e-05, 1.22402e-06, 1.49709e-07, 1.19362e-09),
}  # fmt: skip


def rows(d4, d13, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-196.035, 1.3, (1.84862, 40)),  # 1
        (7.333, 2.61, None),
        (12.234, 2.0, (1.94595, 18)),
        (22.2, d4, None),
        (INF, -0.6, None),  # 5: stop
        (9.518, 2.6, (1.76414, 49)),
        (214.141, 0.39, None),
        (8.427, 2.35, (1.804, 46.6)),
        (-22.459, 0.6, (2.0033, 28.3)),
        (5.869, 2.09, None),  # 10
        (23.556, 1.7, (1.744, 44.8)),
        (-27.683, 0.0, None),
        (INF, d13, None),
        (-20.085, 0.65, (1.70154, 41.2)),
        (-44.834, 0.0, None),  # 15
        (INF, d16, None),
        (22.89, 1.65, (1.60311, 60.6)),
        (-52.715, d18, None),
        (INF, 1.3, (1.51633, 64.1)),
        (INF, 0.64, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8213092B2/embodiment-1")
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

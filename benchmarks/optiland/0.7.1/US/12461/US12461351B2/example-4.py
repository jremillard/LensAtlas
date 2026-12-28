"""US12461351B2/example-4: zoom lens, 22 elements, 45.22 to 129.97 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d14, d21, d23, d26
    1: (45.22, 2.28, 27.16, 3.68, 36.16, 3.05, 19.75),
    2: (71.35, 2.28, 18.01, 29.08, 12.42, 9.14, 12.0),
    3: (129.97, 2.28, 10.12, 54.47, 4.27, 2.4, 1.49),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, 1.12624e-06, -1.78417e-11, -6.44693e-14),
}  # fmt: skip


def rows(d14, d21, d23, d26):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (1922.507, 5.86, (1.58913, 61.1)),  # 1
        (-286.21, 0.2, None),
        (498.754, 2.9, (1.6968, 55.5)),
        (104.455, 28.24, None),
        (-126.974, 2.35, (1.883, 40.8)),  # 5
        (296.167, 3.56, (1.95906, 17.5)),
        (-10606.9, 4.05, None),
        (-1724.57, 8.09, (1.497, 81.5)),
        (-101.685, 0.3, None),
        (158.9, 2.3, (1.84669, 23.9)),  # 10
        (85.064, 10.41, (1.497, 81.5)),
        (-249.215, 0.2, None),
        (78.263, 10.96, (1.713, 53.9)),
        (629.155, d14, None),
        (-407.678, 1.3, (1.53775, 74.7)),  # 15
        (44.75, 4.1, None),
        (-1003.011, 1.2, (1.65412, 39.7)),
        (41.0, 5.86, (1.80808, 22.7)),
        (117.4, 5.08, None),
        (-50.491, 1.3, (1.56883, 56.4)),  # 20
        (-181.162, d21, None),
        (-70.107, 1.4, (1.43875, 94.7)),
        (3927.004, d23, None),
        (INF, 2.4, None),  # 24: stop
        (91.798, 7.51, (1.8919, 37.1)),  # 25
        (-158.716, d26, None),
        (45.603, 6.39, (1.713, 53.9)),
        (278.988, 1.88, None),
        (104.458, 2.0, (1.85478, 24.8)),
        (28.971, 11.39, (1.43875, 94.7)),  # 30
        (-113.841, 3.61, None),
        (381.703, 7.57, (1.62041, 60.3)),
        (-33.958, 1.3, (1.8, 29.8)),
        (-178.262, 0.49, None),
        (114.848, 7.94, (1.89286, 20.4)),  # 35
        (-30.923, 1.2, (1.85025, 30.1)),
        (38.569, 10.34, None),
        (76.23, 3.33, (1.83481, 42.7)),
        (526.28, 53.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461351B2/example-4")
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

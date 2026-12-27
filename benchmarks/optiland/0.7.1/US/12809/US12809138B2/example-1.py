"""US12809138B2/example-1: zoom lens, 12 elements, 12.42 to 29.07 mm, f/4.1 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d8, d17, d21
    1: (12.42, 4.1, 47.72, 18.7, 1.69, 3.2),
    2: (18.65, 5.13, None, 10.05, 2.74, 10.8),
    3: (29.07, 6.4, None, 1.39, 6.86, 15.34),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, 3.64281e-04, 2.03779e-06, -1.61378e-08),
    21: (0.0, 3.50063e-04, 1.61923e-06, -1.64849e-08),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (31.51, 1.0, (1.804, 46.5)),  # 1
        (13.253, 5.81, None),
        (384.169, 1.0, (1.59282, 68.6)),
        (16.237, 2.57, None),
        (20.027, 2.35, (1.85478, 24.8)),  # 5
        (43.038, 2.86, None),
        (-122.389, 1.0, (1.497, 81.5)),
        (153.848, d8, None),
        (-132.462, 2.51, (1.48749, 70.2)),
        (-22.094, 2.5, None),  # 10
        (INF, 0.5, None),  # 11: stop
        (16.955, 4.23, (1.83481, 42.7)),
        (-15.911, 1.9, (1.90366, 31.3)),
        (46.587, 4.62, None),
        (20.752, 0.9, (1.804, 46.5)),  # 15
        (8.522, 3.98, (1.497, 81.5)),
        (-23.714, d17, None),
        (-19.766, 0.8, (1.56732, 42.8)),
        (209.263, 2.07, None),
        (-13.721, 2.0, (1.5311, 55.9)),  # 20
        (-19.057, d21, None),
        (-129.61, 4.47, (1.8515, 40.8)),
        (-26.924, 12.29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12809138B2/example-1")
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

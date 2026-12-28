"""US11640048B2/example-7: zoom lens, 12 elements, 103.01 to 388.49 mm, f/5.66 to 8.24. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d7, d14, d18, d22, d24
    1: (103.01, 5.66, 11.86, 3.83, 43.74, 13.89, 19.04, 8.35, 38.75),
    2: (200.0, 6.74, 6.17, 54.48, 29.71, 8.93, 11.26, 16.13, 57.75),
    3: (388.49, 8.24, 3.19, 85.07, 1.96, 6.36, 2.0, 25.39, 88.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    23: (0.0, -2.02738e-05, 1.15136e-07, -1.58449e-10),
    24: (0.0, -1.75544e-05, 1.08061e-07, -1.59945e-10),
}  # fmt: skip


def rows(d3, d7, d14, d18, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (90.278, 2.21, (1.834, 37.2)),  # 1
        (60.254, 7.53, (1.497, 81.5)),
        (-315.072, d3, None),
        (-100.246, 1.2, (1.72916, 54.7)),
        (30.087, 0.09, None),  # 5
        (30.234, 2.96, (1.90366, 31.3)),
        (70.606, d7, None),
        (34.152, 5.57, (1.48749, 70.2)),
        (-55.107, 0.19, None),
        (42.435, 2.98, (1.56883, 56.4)),  # 10
        (648.789, 1.29, None),
        (-60.449, 1.5, (1.834, 37.2)),
        (86.353, 3.89, None),
        (INF, d14, None),  # 14: stop
        (43.048, 1.46, (2.001, 29.1)),  # 15
        (26.165, 5.88, None),
        (40.924, 3.55, (1.57099, 50.8)),
        (-59.762, d18, None),
        (-155.948, 2.07, (1.84666, 23.8)),
        (-46.076, 1.06, None),  # 20
        (-47.036, 1.2, (1.72916, 54.7)),
        (49.263, d22, None),
        (-53.987, 1.42, (1.5311, 55.9)),
        (-88.772, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11640048B2/example-7")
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

"""US8854504B2/example-5: zoom lens, 9 elements, 18.53 to 53.93 mm, f/3.51 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d18
    1: (18.53, 3.51, 36.4, 24.2, 4.39, 11.21, 18.5),
    2: (31.27, 4.3, 23.6, 9.36, 9.23, 6.37, 28.71),
    3: (53.93, 5.88, 14.21, 1.2, 13.85, 1.75, 47.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.03462e-05, -9.15278e-09, 5.32403e-11, 0.0),
    14: (0.0, -1.84903e-05, 5.43932e-07, -7.69363e-09, 0.0),
    16: (0.0, 5.18742e-05, -5.01621e-08, 1.91723e-09, -6.36803e-12),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (36.644, 1.3, (1.7859, 44.2)),  # 1
        (14.52, 6.52, None),
        (-61.168, 1.1, (1.7725, 49.6)),
        (48.244, 0.25, None),
        (26.532, 2.09, (1.94595, 18)),  # 5
        (56.907, d6, None),
        (30.119, 1.77, (1.58313, 59.4)),
        (-387.552, 5.46, None),
        (25.521, 0.8, (1.84666, 23.9)),
        (12.932, 3.63, (1.6968, 55.5)),  # 10
        (-102.805, 2.0, None),
        (INF, d12, None),  # 12: stop
        (230.938, 1.8, (1.55332, 71.7)),
        (25.036, d14, None),
        (105.356, 1.2, (1.58306, 30.2)),  # 15
        (65.266, 0.91, None),
        (20.759, 2.89, (1.6393, 44.9)),
        (44.624, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8854504B2/example-5")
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

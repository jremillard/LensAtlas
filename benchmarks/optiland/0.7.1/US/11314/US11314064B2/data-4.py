"""US11314064B2/data-4: zoom lens, 18 elements, 24.72 to 102 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d22, d27, d29, d32
    1: (24.72, 4.12, 41.19, 0.8, 26.96, 7.9, 6.2, 6.51, 18.51),
    2: (53.96, 4.12, 21.85, 23.06, 12.42, 4.36, 3.16, 9.93, 32.77),
    3: (102.0, 4.12, 11.98, 41.96, 2.4, 3.25, 1.5, 11.69, 43.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 8.46983e-07, -2.67211e-09, 2.35466e-10, -2.95314e-12, 1.05704e-14),
    27: (0.0, 2.1503e-05, -1.26345e-08, 1.98666e-10, -1.31987e-12, 3.82284e-15),
    32: (0.0, -2.40648e-05, -1.36335e-09, -6.57029e-11, 1.11094e-13, -4.19164e-16),
}  # fmt: skip


def rows(d5, d12, d22, d27, d29, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (180.824, 2.1, (1.80809, 22.8)),  # 1
        (85.891, 5.95, (1.7725, 49.6)),
        (376.338, 0.15, None),
        (57.75, 5.66, (1.72916, 54.7)),
        (121.459, d5, None),  # 5
        (107.116, 1.35, (1.883, 40.8)),
        (18.976, 9.66, None),
        (-74.468, 1.3, (1.53775, 74.7)),
        (22.631, 4.3, (1.85478, 24.8)),
        (52.54, 2.08, None),  # 10
        (61.952, 2.28, (1.883, 40.8)),
        (205.264, d12, None),
        (INF, 0.4, None),  # 13: stop
        (63.944, 2.58, (1.883, 40.8)),
        (242.963, 0.15, None),  # 15
        (32.864, 5.51, (1.497, 81.5)),
        (-26.177, 1.4, (1.95375, 32.3)),
        (-152.899, 1.26, None),
        (-254.605, 1.2, (1.76802, 49.2)),
        (65.0, 0.0, None),  # 20
        (65.0, 1.63, (1.76182, 26.5)),
        (336.267, d22, None),
        (35.515, 5.72, (1.497, 81.5)),
        (-32.768, 0.15, None),
        (92.018, 3.02, (1.497, 81.5)),  # 25
        (-47.866, 1.2, (1.854, 40.4)),
        (-69.489, d27, None),
        (39.516, 0.88, (1.95375, 32.3)),
        (19.94, d29, None),
        (32.993, 4.92, (1.69895, 30.1)),  # 30
        (112.565, 1.7, (1.55332, 71.7)),
        (21.166, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11314064B2/data-4")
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

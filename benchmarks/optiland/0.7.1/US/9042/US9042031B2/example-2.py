"""US9042031B2/example-2: zoom lens, 13 elements, 5 to 60 mm, f/3.03 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d21, d23, d26, d30
    1: (5.0, 3.03, 34.29, 0.92, 5.87, 19.68, 4.27, 5.31, 5.81, 0.498896),
    2: (21.13, 4.8, 10.39, 10.89, 1.81, 4.25, 19.69, 4.21, 6.91, 0.513101),
    3: (60.0, 5.74, 3.7, 19.42, 0.8, 0.4, 23.55, 7.97, 3.15, 0.485224),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-584.572, 5.80292e-06, 0.0, 0.0),
    7: (-0.206745, 2.32185e-05, 0.0, 0.0),
    14: (-1.48996, 1.03367e-04, 8.33874e-07, -1.69131e-08),
    15: (22.795, 5.55581e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d21, d23, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (36.494, 1.1, (1.84666, 23.8)),  # 1
        (21.159, 3.6, (1.48749, 70.2)),
        (150.416, 0.1, None),
        (25.465, 2.2, (1.7725, 49.6)),
        (155.076, d5, None),  # 5
        (-90.487, 1.05, (1.85135, 40.1)),
        (6.318, 3.93, None),
        (-11.9, 0.6, (1.883, 40.8)),
        (-102.709, 0.1, None),
        (32.503, 1.6, (1.94595, 18)),  # 10
        (-30.67, d11, None),
        (INF, 8.5, (1.834, 37.2)),
        (INF, d13, None),
        (9.635, 2.3, (1.55332, 71.7)),
        (-65.191, 1.0, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (10.943, 0.6, (1.84666, 23.8)),
        (7.785, 1.06, None),
        (-1787.869, 2.1, (1.48749, 70.2)),
        (-7.785, 0.6, (1.883, 40.8)),  # 20
        (-12.079, d21, None),
        (-54.003, 0.7, (1.48749, 70.2)),
        (59.655, d23, None),
        (14.383, 2.4, (1.51633, 64.1)),
        (-24.673, 0.7, (1.84666, 23.8)),  # 25
        (-51.61, d26, None),
        (INF, 0.3, (1.51633, 64.1)),
        (INF, 1.6, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9042031B2/example-2")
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

"""US9648244B2/example-2: zoom lens, 21 elements, 7.8 to 169.41 mm, f/1.8 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d18, d21, d23
    1: (7.8, 1.8, 35.19, 0.49, 59.0, 6.77, 6.07),
    2: (13.13, 1.8, 22.73, 15.84, 31.31, 11.81, 13.37),
    3: (27.82, 1.8, 11.18, 34.78, 11.27, 16.3, 9.98),
    4: (112.69, 1.8, 2.79, 53.74, 7.76, 8.46, 2.36),
    5: (169.41, 2.7, 1.86, 56.04, 12.97, 1.38, 1.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    23: (-0.768287, 2.36357e-06, 5.80132e-10, 1.25835e-11, -7.28207e-14, 1.30593e-16),
}  # fmt: skip


def rows(d11, d18, d21, d23):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (-170.443, 2.3, (1.72047, 34.7)),  # 1
        (153.262, 5.28, None),
        (1004.829, 2.2, (1.84666, 23.8)),
        (356.811, 8.44, (1.43875, 94.9)),
        (-161.473, 0.4, None),  # 5
        (159.276, 11.44, (1.43387, 95.1)),
        (-126.268, 7.03, None),
        (128.26, 7.44, (1.5924, 68.3)),
        (-593.78, 0.15, None),
        (64.05, 6.08, (1.72916, 54.7)),  # 10
        (130.917, d11, None),
        (63.264, 1.0, (1.883, 40.8)),
        (14.945, 6.2, None),
        (-46.598, 6.81, (1.80809, 22.8)),
        (-12.673, 0.75, (1.883, 40.8)),  # 15
        (80.41, 0.18, None),
        (29.776, 2.34, (1.6668, 33)),
        (74.506, d18, None),
        (-38.098, 0.75, (1.757, 47.8)),
        (51.261, 2.5, (1.84649, 23.9)),  # 20
        (17678.609, d21, None),
        (65.511, 5.22, (1.64, 60.1)),
        (-47.44, d23, None),
        (INF, 2.0, None),  # 24: stop
        (56.544, 5.88, (1.51742, 52.4)),  # 25
        (-41.757, 1.0, (1.834, 37.2)),
        (1320.495, 36.0, None),
        (-559.943, 3.38, (1.51633, 64.1)),
        (-45.131, 0.13, None),
        (-471.389, 0.8, (1.801, 35)),  # 30
        (35.833, 4.9, (1.50127, 56.5)),
        (-260.827, 0.15, None),
        (51.16, 6.67, (1.48749, 70.2)),
        (-32.939, 0.85, (1.883, 40.8)),
        (-91.233, 0.29, None),  # 35
        (54.868, 3.41, (1.51633, 64.1)),
        (-250.875, 4.5, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.07, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9648244B2/example-2")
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
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

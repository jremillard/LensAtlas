"""US8908273B2/example-4: zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d12, d14, d22, d31
    1: (16.48, 2.884, 54.0, 27.36, 5.02, 3.17, 12.5, 38.536359),
    2: (24.0, 2.884, None, 11.18, 5.4, 6.73, 5.72, 49.042187),
    3: (33.95, 2.884, None, 1.63, 5.73, 9.47, 0.15, 64.260556),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.651e-06, 3.597e-09, -1.035e-12, -4.251e-15, 3.834e-18),
    2: (-0.82, 5.946e-06, -6.965e-09, 8.384e-11, 0.0, 0.0),
    7: (-29.387, 1.15e-05, -2.848e-08, 3.562e-11, 0.0, 0.0),
    22: (-0.284, 3.171e-07, 4.652e-10, -1.605e-12, 1.111e-14, 0.0),
    31: (3.852, 1.066e-05, 9.341e-09, -1.234e-13, 9.226e-14, 4.038e-18),
}  # fmt: skip


def rows(d9, d12, d14, d22, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (54.854, 3.0, (1.7669, 46.85)),  # 1
        (14.895, 12.52, None),
        (-119.197, 1.55, (1.883, 40.76)),
        (153.8, 2.37, None),
        (-99.957, 1.5, (1.58117, 55.8)),  # 5
        (70.459, 0.2, (1.55389, 38.09)),
        (70.337, 1.0, None),
        (58.073, 5.12, (1.6987, 28.35)),
        (-102.834, d9, None),
        (60.699, 1.05, (1.84666, 23.78)),  # 10
        (26.752, 5.02, (1.61593, 42)),
        (-96.705, d12, None),
        (44.671, 4.86, (1.5542, 52.03)),
        (-85.562, d14, None),
        (INF, 1.69, None),  # 15: stop
        (-107.454, 2.32, (1.834, 24.05)),
        (-45.271, 1.0, (1.87834, 37.97)),
        (48.988, 4.58, None),
        (-27.883, 0.8, (1.88105, 40.81)),
        (-84.274, 0.15, None),  # 20
        (137.079, 4.27, (1.84666, 23.78)),
        (-48.636, d22, None),
        (32.159, 8.01, (1.49782, 82.51)),
        (-36.284, 1.1, (1.85199, 41.55)),
        (486.061, 0.05, None),  # 25
        (51.543, 6.05, (1.49782, 82.51)),
        (-53.717, 0.15, None),
        (50.562, 1.1, (1.883, 40.76)),
        (21.393, 11.71, (1.49782, 82.51)),
        (-39.794, 1.6, (1.883, 40.76)),  # 30
        (-91.946, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908273B2/example-4")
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

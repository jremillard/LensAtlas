"""US10969564B2/data-5: zoom lens, 13 elements, 9.06 to 42.7 mm, f/1.86 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d12, d18, d20, d22, d26
    1: (9.06, 1.86, 35.52, 0.38, 11.97, 5.3, 4.27, 4.49, 2.2, 4.76),
    2: (19.0, 2.54, 21.73, 7.13, 2.9, 2.81, 4.77, 2.97, 10.64, 5.33),
    3: (42.7, 2.88, 10.47, 18.39, 0.35, 0.56, 1.0, 11.85, 13.11, 5.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.19738e-05, -5.52495e-07, 4.65748e-09, -1.88768e-11, 0.0),
    5: (-1.97595, 2.40351e-04, 1.46776e-07, -7.54743e-09, 3.88383e-10, -3.00886e-12),
    13: (0.0, -4.11176e-05, 3.62581e-07, -1.09746e-08, 7.46484e-11, -8.64287e-13),
    14: (0.0, 2.0277e-05, 2.96434e-07, -8.55398e-09, 0.0, 0.0),
    21: (0.0, -1.07827e-05, -9.18784e-08, 2.14774e-09, -1.28231e-11, 0.0),
    25: (0.0, -8.35025e-05, 4.26152e-07, -1.61929e-09, -6.48141e-13, 0.0),
    26: (0.0, -6.48281e-05, 5.25379e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11, d12, d18, d20, d22, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (35.016, 0.94, (1.92286, 18.9)),  # 1
        (24.636, 3.83, (1.7725, 49.6)),
        (524.381, d3, None),
        (83.629, 0.8, (1.85135, 40.1)),
        (10.976, 3.86, None),  # 5
        (-30.948, 0.55, (1.883, 40.8)),
        (35.243, 0.05, None),
        (23.631, 2.04, (2.00272, 19.3)),
        (-58.394, 1.09, None),
        (-15.888, 0.48, (1.65412, 39.7)),  # 10
        (-65.214, d11, None),
        (INF, d12, None),  # 12: stop
        (14.254, 2.68, (1.85135, 40.1)),
        (-111.678, 0.1, None),
        (13.796, 2.36, (1.804, 46.6)),  # 15
        (-195.297, 0.45, (1.85478, 24.8)),
        (8.907, 3.23, None),
        (INF, d18, None),
        (22.877, 2.27, (1.497, 81.5)),
        (-90.5, d20, None),  # 20
        (35.992, 1.63, (1.76802, 49.2)),
        (434.059, d22, None),
        (-90.713, 0.55, (1.95906, 17.5)),
        (63.503, 0.05, None),
        (22.714, 1.78, (1.85135, 40.1)),  # 25
        (77.395, d26, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10969564B2/data-5")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

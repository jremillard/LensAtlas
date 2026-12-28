"""US12645058B2/example-4: zoom lens, 11 elements, 51.47 to 210.87 mm, f/5.1 to 7.24. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d3, d6, d11, d15, d18, d20
    1: (51.47, 5.1, 14.86, 2.0, 20.6, 9.66, 16.75, 9.65, 15.54),
    2: (114.27, 6.43, 6.82, 38.81, 13.52, 3.63, 9.01, 31.86, 14.18),
    3: (210.87, 7.24, 3.71, 59.86, 4.06, 1.0, 2.11, 44.34, 20.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 2.95366e-05, 1.01448e-07, -4.38121e-09, 1.20732e-10, -1.07166e-12),
}  # fmt: skip


def rows(d3, d6, d11, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (48.458, 1.5, (1.91082, 35.2)),  # 1
        (35.037, 5.15, (1.497, 81.5)),
        (-366.33, d3, None),
        (-56.903, 0.8, (1.7725, 49.6)),
        (16.111, 2.23, (2.0509, 26.9)),  # 5
        (31.017, d6, None),
        (INF, 0.38, None),  # 7: stop
        (23.604, 3.3, (1.48749, 70.2)),
        (-38.962, 3.39, None),
        (-19.447, 1.0, (1.84666, 23.9)),  # 10
        (-33.056, d11, None),
        (58.134, 3.39, (1.497, 81.5)),
        (-19.972, 1.08, None),
        (-24.146, 1.9, (1.5311, 55.9)),
        (-36.705, d15, None),  # 15
        (-173.201, 1.5, (1.89286, 20.4)),
        (-42.875, 0.7, (1.7725, 49.6)),
        (34.214, d18, None),
        (-20.708, 2.0, (1.67118, 59.7)),
        (-23.875, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12645058B2/example-4")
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

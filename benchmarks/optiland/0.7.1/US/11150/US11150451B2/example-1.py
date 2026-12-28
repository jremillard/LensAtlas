"""US11150451B2/example-1: zoom lens, 13 elements, 51.5 to 242.5 mm, f/4.49 to 6.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d24
    1: (51.5, 4.49, 16.0, 2.5, 28.894, 21.267, 19.64181),
    2: (146.99, 5.35, 5.5, 30.824, 10.857, 10.703, 42.682647),
    3: (242.5, 6.35, 3.4, 37.428, 1.75, 2.182, 69.910782),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -8.52477e-06, -4.03131e-09, 1.30869e-11, -1.23416e-13),
}  # fmt: skip


def rows(d5, d12, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (62.6594, 3.856, (1.5168, 63.9)),  # 1
        (154.73019, 0.15, None),
        (60.57662, 2.0, (1.8919, 37.1)),
        (35.51015, 7.425, (1.49782, 82.6)),
        (-265.34719, d5, None),  # 5
        (101.41493, 1.5, (1.49782, 82.6)),
        (42.78933, 2.88, None),
        (-95.81122, 1.5, (1.755, 52.3)),
        (95.81122, 2.6, None),
        (-57.21453, 1.5, (1.7725, 49.6)),  # 10
        (45.10341, 3.196, (1.80809, 22.7)),
        (-332.69479, d12, None),
        (INF, 1.0, None),  # 13: stop
        (25.99484, 3.973, (1.59201, 67)),
        (INF, 14.392, None),  # 15
        (125.51396, 1.5, (2.00069, 25.5)),
        (23.07932, 3.872, (1.49782, 82.6)),
        (-67.48646, 2.834, None),
        (98.90402, 2.608, (1.80194, 26.4)),
        (-98.90402, d20, None),  # 20
        (-66.56598, 2.765, (1.85895, 22.7)),
        (-32.4798, 4.143, None),
        (-26.59956, 1.5, (1.7725, 49.6)),
        (105.53899, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150451B2/example-1")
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

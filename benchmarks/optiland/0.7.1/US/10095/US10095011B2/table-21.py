"""US10095011B2/table-21: zoom lens, 19 elements, 16.48 to 48.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d33
    1: (16.48, 2.9, 42.0, 2.796, 21.573, 7.37, 37.497403),
    2: (28.36, 2.9, 26.8, 16.28, 8.568, 3.035, 51.655427),
    3: (48.5, 2.9, 16.3, 31.927, 1.1, 1.0, 68.114684),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.7e-05, -3.432e-08, 1.658e-10, -4.525e-13, 6.761e-16),
    19: (0.0, -2.771e-06, -1.861e-09, -4.742e-12, 3.439e-14, 0.0),
    28: (0.0, 2.556e-05, 5.477e-09, 2.109e-11, -6.647e-14, 0.0),
}  # fmt: skip


def rows(d5, d15, d23, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (309.418, 1.5, (1.84666, 23.8)),  # 1
        (116.562, 4.919, (1.7725, 49.6)),
        (399.631, 0.15, None),
        (58.904, 5.44, (1.7725, 49.6)),
        (141.429, d5, None),  # 5
        (76.59, 0.3, (1.52972, 42.7)),
        (52.848, 1.2, (1.883, 40.8)),
        (15.738, 10.555, None),
        (-41.158, 1.0, (1.883, 40.8)),
        (54.083, 0.647, None),  # 10
        (39.975, 5.107, (1.59551, 39.2)),
        (-29.412, 1.698, None),
        (-19.368, 1.0, (1.72916, 54.7)),
        (112.517, 3.324, (1.84666, 23.8)),
        (-45.494, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (51.429, 1.2, (1.84666, 23.8)),
        (41.143, 4.467, (1.83481, 42.7)),
        (-67.028, 0.2, None),
        (38.776, 4.342, (1.497, 81.6)),  # 20
        (-837.668, 2.285, None),
        (-35.794, 1.637, (1.883, 40.8)),
        (112.389, d23, None),
        (38.802, 7.951, (1.497, 81.6)),
        (-41.732, 1.0, None),  # 25
        (-1416.037, 2.0, (1.84666, 23.8)),
        (80.556, 0.5, (1.52972, 42.7)),
        (412.606, 2.137, None),
        (-64.326, 1.0, (1.90366, 31.3)),
        (80.112, 5.9, (1.497, 81.6)),  # 30
        (-36.795, 1.0, None),
        (-267.159, 5.727, (1.744, 44.8)),
        (-40.714, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095011B2/table-21")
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

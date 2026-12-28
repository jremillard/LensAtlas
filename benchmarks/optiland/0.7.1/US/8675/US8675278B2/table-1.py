"""US8675278B2/table-1: zoom lens, 12 elements, 4.5 to 81 mm, f/3.6 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d24, d28
    1: (4.5, 3.6, 44.2, 0.4, 15.92, 5.563, 3.807, 0.588048),
    2: (19.0, 5.0, 11.5, 15.124, 5.014, 8.308, 10.171, 0.584713),
    3: (81.0, 6.0, 2.7, 27.439, 0.997, 18.858, 2.024, 0.594261),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -7.322e-05, -1.316e-05, 7.02e-07, -1.332e-08),
    12: (0.0, -4.612e-06, -3.441e-06, 3.197e-07, 0.0),
    14: (-1.0, -1.129e-04, 6.733e-06, 2.654e-07, -1.777e-07),
    15: (0.0, 3.024e-05, 1.825e-05, -2.052e-06, 0.0),
    21: (0.0, -1.686e-04, 3.03e-05, -2.347e-06, 5.855e-08),
    22: (0.0, 2.038e-03, -1.498e-04, 1.536e-06, 5.729e-08),
    23: (0.0, 1.995e-03, -1.602e-04, 3.426e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d20, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (34.605, 0.9, (2.001, 29.1)),  # 1
        (24.193, 0.2, None),
        (24.577, 3.3, (1.435, 95)),
        (1738.451, 0.1, None),
        (25.784, 2.65, (1.59282, 68.6)),  # 5
        (173.956, d6, None),
        (98.562, 0.7, (1.883, 40.8)),
        (5.65, 2.6, None),
        (-18.251, 0.7, (1.72916, 54.7)),
        (7.819, 0.1, None),  # 10
        (7.231, 1.92, (1.82115, 24.1)),
        (-1000.0, d12, None),
        (INF, 0.6, None),  # 13: stop
        (8.257, 1.28, (1.59201, 67)),
        (-33.929, 0.1, None),  # 15
        (6.125, 1.6, (1.48749, 70.4)),
        (-12.378, 0.65, (1.90366, 31.3)),
        (-26.434, 0.1, None),
        (10.27, 0.6, (1.91082, 35.2)),
        (4.195, d20, None),  # 20
        (12.255, 2.46, (1.54358, 55.7)),
        (-13.877, 0.1, None),
        (-13.628, 0.7, (1.60641, 27.2)),
        (-145.412, d24, None),
        (INF, 0.3, (1.5168, 64.2)),  # 25
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8675278B2/table-1")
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

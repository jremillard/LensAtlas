"""US8339501B2/embodiment-10: zoom lens, 16 elements, 4.6 to 124.328 mm, f/2.9 to 6.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d15, d24, d28, d30
    1: (4.5997, 2.89948, 43.3785, 0.236, 31.5951, 3.0, 10.3872, 6.9885, 0.879399),
    2: (23.92, 3.92751, None, 25.3951, 5.9834, 2.0, 20.6588, 16.9953, 0.874064),
    3: (124.3283, 6.08852, None, 45.8431, 2.1719, 0.0, 43.4677, 6.6496, 0.858603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 1.22132e-04, -2.75188e-06, 4.30462e-08, -5.07521e-10, 2.38412e-12),
    8: (0.0, 7.78501e-05, -3.68569e-06, 5.45056e-08, 1.51117e-09, -1.25842e-10),
    17: (0.0, -7.71179e-05, 1.26485e-07, -3.07776e-09, 0.0, 0.0),
    25: (0.0, 3.066e-06, -4.34242e-08, 2.31791e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d15, d24, d28, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (84.789, 1.25, (1.85026, 32.3)),  # 1
        (40.907, 0.44, None),
        (41.192, 5.428, (1.497, 81.6)),
        (-318.815, 0.15, None),
        (37.555, 3.384, (1.618, 63.3)),  # 5
        (145.93, d6, None),
        (192.241, 1.2, (1.8047, 41)),
        (7.088, 4.715, None),
        (-20.466, 0.7, (1.8042, 46.5)),
        (22.642, 0.01, (1.56732, 42.8)),  # 10
        (22.642, 1.488, (1.92286, 20.9)),
        (297.562, 0.15, None),
        (20.014, 1.27, (1.92286, 20.9)),
        (50.677, d14, None),
        (INF, d15, None),  # 15: stop
        (INF, 1.2, None),
        (13.167, 1.785, (1.58332, 59.1)),
        (-96.021, 4.175, None),
        (25.759, 1.256, (1.62299, 58.1)),
        (-41.299, 0.01, (1.56732, 42.8)),  # 20
        (-41.299, 0.7, (1.8061, 33.3)),
        (12.983, 0.5, None),
        (30.871, 1.557, (1.497, 81.6)),
        (-19.557, d24, None),
        (20.523, 2.173, (1.60602, 57.4)),  # 25
        (-27.467, 0.01, (1.56732, 42.8)),
        (-27.467, 0.6, (1.71736, 29.5)),
        (-447.824, d28, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8339501B2/embodiment-10")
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

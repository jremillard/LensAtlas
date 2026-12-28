"""US9915811B2/table-51: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 27.248, 5.11, 25.42, 66.011809),
    2: (34.99, 4.6, 39.0, 17.502, 9.233, 16.55, 74.875919),
    3: (43.87, 4.6, 32.5, 9.675, 15.476, 5.87, 85.564091),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.736e-06, -1.235e-09, 2.36e-13, -2.427e-15),
    29: (0.0, -3.584e-06, 2.059e-09, -1.162e-11, 4.874e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (65.3, 2.05, (1.816, 46.6)),  # 1
        (27.5, 0.2, (1.52972, 42.7)),
        (23.026, 7.58, None),
        (50.032, 1.65, (1.72916, 54.7)),
        (27.123, 9.23, None),  # 5
        (-119.3, 2.0, (1.72916, 54.7)),
        (58.906, 5.65, None),
        (62.025, 7.43, (1.72047, 34.7)),
        (-247.562, d9, None),
        (74.635, 3.8, (1.6134, 44.3)),  # 10
        (803.387, 2.07, None),
        (129.693, 1.5, (1.8, 29.9)),
        (28.74, 6.08, (1.60342, 38)),
        (-678.444, 6.519, None),
        (59.735, 3.83, (1.48749, 70.2)),  # 15
        (-95.576, 1.58, None),
        (INF, d17, None),  # 17: stop
        (-79.495, 1.5, (1.83481, 42.7)),
        (33.95, 4.95, (1.65412, 39.7)),
        (-56.518, 0.98, None),  # 20
        (-254.8, 1.5, (1.834, 37.2)),
        (56.444, 1.03, None),
        (53.174, 2.52, (1.80518, 25.4)),
        (209.861, d24, None),
        (33.84, 6.0, (1.618, 63.4)),  # 25
        (INF, 1.5, (1.72916, 54.7)),
        (21.95, 12.16, (1.497, 81.6)),
        (-54.079, 0.75, None),
        (198.653, 0.27, (1.52972, 42.7)),
        (198.653, 2.1, (1.834, 37.2)),  # 30
        (34.541, 6.33, (1.48749, 70.2)),
        (-1261.416, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-51")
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

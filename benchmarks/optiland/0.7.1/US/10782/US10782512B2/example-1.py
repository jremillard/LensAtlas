"""US10782512B2/example-1: zoom lens, 18 elements, 16.49 to 77.79 mm, f/2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d27, d32
    1: (16.49, 2.72, 43.2, 2.1, 18.846, 1.434, 9.397, 37.993874),
    2: (35.0, 2.72, None, 17.73, 7.642, 6.306, 4.525, 49.377794),
    3: (77.79, 2.72, None, 35.502, 1.11, 9.411, 1.42, 63.528107),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.91866e-05, -3.07743e-08, -1.44905e-10, 1.15106e-12, -1.9869e-15),
    23: (0.0, 3.75789e-06, -1.80254e-08, 0.0, 0.0, 0.0),
    32: (0.0, 7.4636e-06, 8.05331e-09, -4.65179e-11, 2.16314e-13, 0.0),
}  # fmt: skip


def rows(d5, d14, d22, d27, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (142.08408, 1.8, (1.84666, 23.8)),  # 1
        (61.989, 6.8, (1.59319, 67.9)),
        (2234.55748, 0.1, None),
        (54.61907, 4.4, (1.816, 46.6)),
        (160.87634, d5, None),  # 5
        (111.35036, 0.2, (1.56093, 36.6)),
        (74.66256, 1.2, (1.816, 46.6)),
        (13.29818, 6.45, None),
        (-26.94042, 1.0, (1.816, 46.6)),
        (41.14663, 0.8, None),  # 10
        (38.15106, 4.5, (1.84666, 23.8)),
        (-28.49989, 0.5, None),
        (-21.99346, 1.0, (1.883, 40.7)),
        (-53.69291, d14, None),
        (INF, 1.6, None),  # 15: stop
        (237.4024, 3.5, (1.54814, 45.8)),
        (-29.52544, 0.15, None),
        (41.68613, 4.2, (1.51742, 52.2)),
        (-26.949, 1.1, (1.902, 25.3)),
        (-425.16586, 0.1, None),  # 20
        (37.61777, 2.85, (1.49782, 82.6)),
        (-64.06628, d22, None),
        (-69.82119, 0.8, (1.7905, 45)),
        (24.8201, 2.0, (1.902, 25.3)),
        (100.53108, 2.55, None),  # 25
        (-22.07831, 1.0, (1.816, 46.6)),
        (-33.57787, d27, None),
        (INF, 4.6, (1.49782, 82.6)),
        (-20.9967, 0.1, None),
        (71.45078, 6.1, (1.49782, 82.6)),  # 30
        (-20.0484, 1.2, (1.88202, 37.2)),
        (-55.06437, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10782512B2/example-1")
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

"""US9880374B2/table-1: zoom lens, 19 elements, 71.847 to 194.907 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d7, d14, d24, d29
    1: (71.847, 4.12, 15.9, 2.0, 2.0, 19.417, 6.818, 6.412),
    2: (119.965, 4.12, None, 31.533, 11.136, 10.281, 6.598, 6.632),
    3: (194.907, 4.12, None, 49.221, 19.417, 2.0, 3.0, 10.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -6.1788e-06, -3.7337e-08, 3.3864e-10, -1.2294e-12),
    22: (0.0, 1.5086e-06, -4.6567e-08, 3.3627e-10, -1.2105e-12),
}  # fmt: skip


def rows(d5, d7, d14, d24, d29):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (120.0, 2.0, (1.834, 37.35)),  # 1
        (57.239, 9.276, (1.497, 81.61)),
        (320.539, 0.2, None),
        (73.168, 8.392, (1.437, 95.1)),
        (-3965.989, d5, None),  # 5
        (1541.496, 2.39, (1.8467, 23.78)),
        (-170.858, d7, None),
        (492.161, 1.2, (1.8348, 42.72)),
        (27.046, 2.455, None),
        (36.916, 1.2, (1.5168, 64.2)),  # 10
        (21.061, 3.879, (1.7618, 26.61)),
        (68.978, 2.509, None),
        (-44.669, 1.2, (1.9004, 37.37)),
        (-332.526, d14, None),
        (56.572, 3.085, (1.9108, 35.25)),  # 15
        (-211.213, 2.0, None),
        (INF, 12.559, None),  # 17: stop
        (34.445, 5.018, (1.497, 81.61)),
        (-32.165, 1.5, (1.9212, 23.96)),
        (41.507, 2.918, None),  # 20
        (44.633, 3.964, (1.5831, 59.46)),
        (-63.99, 4.011, None),
        (140.427, 3.065, (2.0006, 25.46)),
        (-71.525, d24, None),
        (54.961, 2.899, (1.8467, 23.78)),  # 25
        (-211.629, 1.0, (1.9108, 35.25)),
        (21.897, 3.828, None),
        (-45.718, 1.2, (1.497, 81.61)),
        (-96.685, d29, None),
        (186.962, 4.049, (1.8467, 23.78)),  # 30
        (-69.978, 0.2, None),
        (65.001, 1.5, (1.8348, 42.72)),
        (35.194, 6.473, None),
        (-24.851, 1.5, (1.8467, 23.78)),
        (-30.996, 24.383, None),  # 35
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9880374B2/table-1")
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

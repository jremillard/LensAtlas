"""US9052496B2/example-2: zoom lens, 12 elements, 12.25 to 68.59 mm, f/3.9 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21
    1: (12.25, 3.9, 42.6, 0.5, 4.542, 4.582, 1.207, 3.331),
    2: (28.009, 5.5, None, 8.277, 3.373, 1.0, 3.342, 17.478),
    3: (68.59, 6.1, None, 28.177, 1.0, 1.0, 3.917, 24.558),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -9.4455e-04, 4.279e-05, -1.4902e-06, 2.5533e-08),
    9: (0.0, -9.3512e-04, 4.6723e-05, -1.7357e-06, 3.248e-08),
    13: (0.0, 6.5524e-06, -4.2717e-07, -2.2891e-08, 3.4152e-10),
    14: (0.0, 3.5768e-07, -2.1268e-06, -4.9995e-08, 8.9886e-10),
    18: (0.0, -3.2477e-05, -6.2036e-06, -1.488e-07, -3.8629e-10),
    19: (0.0, 3.958e-04, -8.1836e-08, -1.7631e-07, 2.3699e-09),
    20: (0.0, 4.3981e-04, -5.8985e-06, -3.2607e-07, 7.6928e-09),
    21: (0.0, 4.9199e-04, -7.8843e-06, -2.6016e-07, 6.5765e-09),
    22: (0.0, -2.7596e-06, 2.8738e-08, 3.1392e-09, -2.1852e-11),
    23: (0.0, 3.2459e-05, -3.004e-07, 5.9187e-09, -2.6451e-11),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (44.384, 1.4, (1.84666, 23.78)),  # 1
        (32.017, 4.9, (1.618, 63.33)),
        (113.477, 0.1, None),
        (41.622, 3.2, (1.618, 63.33)),
        (107.616, d5, None),  # 5
        (42.933, 1.2, (1.883, 40.76)),
        (8.036, 5.427, None),
        (-15.59, 1.1, (1.72903, 54.04)),
        (24.516, 0.1, None),
        (42.804, 1.8, (1.94595, 17.98)),  # 10
        (-42.208, d11, None),
        (INF, d12, None),  # 12: stop
        (9.509, 3.0, (1.59201, 67.02)),
        (115.899, 0.432, None),
        (12.583, 5.332, (1.497, 81.54)),  # 15
        (-8.327, 0.7, (1.90366, 31.32)),
        (-70.18, 0.1, None),
        (31.798, 1.6, (1.6935, 53.18)),
        (-79.446, d19, None),
        (-38.464, 0.8, (1.53071, 55.69)),  # 20
        (23.597, d21, None),
        (-60.763, 4.832, (1.53071, 55.69)),
        (-17.021, 13.898, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9052496B2/example-2")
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

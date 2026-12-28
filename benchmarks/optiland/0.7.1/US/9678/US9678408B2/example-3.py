"""US9678408B2/example-3: zoom lens, 11 elements, 15.62 to 42.97 mm, f/2.5 to 3.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d7, d12, d15, d18, d20
    1: (15.62, 2.5, 35.65, 23.87, 5.69, 7.91, 0.77, 13.12, 3.0),
    2: (28.71, 2.88, 24.78, 0.9, 5.98, 6.38, 2.32, 5.1, 19.72),
    3: (42.97, 3.15, 17.63, 0.83, 0.09, 3.87, 4.69, 16.31, 16.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.98556e-06, -1.67674e-08, 2.77032e-10, -5.91334e-13),
    3: (0.0, 7.53013e-07, -1.77568e-08, -2.20841e-10, -2.23602e-13),
    8: (0.0, -9.98361e-06, -3.47467e-08, 2.21342e-10, -1.24169e-12),
    18: (0.0, 5.35227e-05, 9.26754e-08, -1.21473e-09, 0.0),
}  # fmt: skip


def rows(d6, d7, d12, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (98.173, 1.73, (1.71166, 48.2)),  # 1
        (16.453, 4.76, None),
        (-90.329, 0.99, (1.85135, 40.1)),
        (57.235, 0.38, None),
        (35.708, 1.69, (1.94595, 18)),  # 5
        (113.336, d6, None),
        (INF, d7, None),  # 7: stop
        (21.957, 3.01, (1.83614, 42.5)),
        (-231.87, 1.32, None),
        (19.661, 3.48, (1.83586, 42.7)),  # 10
        (-86.236, 1.4, (1.85478, 24.8)),
        (12.5, d12, None),
        (16.786, 0.68, (1.83781, 39.2)),
        (9.994, 5.45, (1.73277, 53.8)),
        (-33.504, d15, None),  # 15
        (-32.117, 2.03, (1.84653, 23.8)),
        (-13.459, 0.58, (1.83629, 40.8)),
        (26.978, d18, None),
        (49.908, 3.15, (1.497, 81.5)),
        (-60.395, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9678408B2/example-3")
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

"""US11231566B2/example-4: zoom lens, 12 elements, 24.72 to 67.9 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d19, d23, d25
    1: (24.72, 4.0, 44.8, 2.0, 24.453, 3.531, 30.484, 0.101),
    2: (46.32, 4.0, None, 18.027, 5.483, 1.737, 46.169, 0.102),
    3: (67.9, 4.0, None, 34.324, 0.1, 0.1, 56.802, 0.102),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9.70747e-06, -3.5277e-08, 6.58152e-11, -4.95165e-14),
    5: (-1.0, 2.00742e-05, 3.39646e-08, -2.35998e-10, 6.14412e-13),
    11: (0.0, -1.87683e-05, -3.17314e-08, -8.74929e-11, 1.27393e-13),
    18: (0.0, -2.29499e-05, -5.63341e-08, 5.89446e-10, -2.45654e-12),
    19: (0.0, 2.51719e-05, -1.53372e-07, 1.18933e-09, -4.11191e-12),
    23: (0.0, -2.18656e-06, 7.65289e-08, -5.83461e-10, 2.30823e-12),
}  # fmt: skip


def rows(d3, d9, d19, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (87.62477, 2.15, (1.84666, 23.8)),  # 1
        (57.73166, 8.6, (1.755, 52.3)),
        (1380.4794, d3, None),
        (-252.60716, 2.0, (1.85135, 40.1)),
        (19.73259, 11.312, None),  # 5
        (-40.46779, 1.5, (1.49782, 82.6)),
        (146.36804, 0.1, None),
        (64.01884, 4.055, (2.001, 29.1)),
        (-126.68848, d9, None),
        (INF, 1.5, None),  # 10: stop
        (30.22445, 3.0, (1.59201, 67)),
        (51.2763, 5.037, None),
        (57.69494, 3.0, (1.85896, 22.7)),
        (-45.14666, 0.1, None),
        (106.93037, 4.3, (1.49782, 82.6)),  # 15
        (-30.19382, 1.5, (1.85896, 22.7)),
        (23.72608, 2.966, None),
        (23.40247, 6.0, (1.4971, 81.5)),
        (-18.45086, d19, None),
        (757.78393, 2.8, (1.92119, 24)),  # 20
        (-62.34786, 0.172, None),
        (-73.09604, 1.5, (1.80139, 45.5)),
        (26.98448, d23, None),
        (INF, 1.5, (1.5168, 64.1)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11231566B2/example-4")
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
    # From surface 23, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

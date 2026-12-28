"""US10761304B2/example-1: zoom lens, 16 elements, 72.1 to 292 mm, f/4.54 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d29
    1: (72.1, 4.54, 16.8, 2.0, 41.625, 21.563, 2.0, 38.31004),
    2: (99.9, 4.73, 11.96, 26.394, 32.81, 20.201, 3.362, 41.110182),
    3: (292.0, 5.88, 4.13, 73.625, 2.0, 21.407, 2.156, 61.305488),
}


def rows(d5, d12, d18, d21, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (443.9646, 3.817, (1.48749, 70.31)),  # 1
        (-469.6963, 0.2, None),
        (100.9381, 1.7, (1.6727, 32.19)),
        (64.8256, 8.767, (1.497, 81.73)),
        (2578.1121, d5, None),  # 5
        (189.1236, 1.0, (1.7725, 49.62)),
        (35.4799, 7.123, None),
        (37.2041, 2.691, (1.80518, 25.45)),
        (57.9432, 4.513, None),
        (-64.2854, 1.0, (1.67003, 47.14)),  # 10
        (37.2626, 3.5, (1.7552, 27.57)),
        (146.7584, d12, None),
        (107.2202, 3.817, (1.8061, 40.97)),
        (-71.1994, 0.2, None),
        (41.9753, 5.272, (1.497, 81.73)),  # 15
        (-54.1569, 1.0, (1.85026, 32.35)),
        (154.3187, 1.508, None),
        (INF, d18, None),  # 18: stop
        (104.1819, 4.528, (1.5168, 63.88)),
        (-28.6539, 1.0, (1.801, 34.92)),  # 20
        (-53.7161, d21, None),
        (-120.9949, 1.0, (1.90366, 31.27)),
        (61.5584, 10.276, None),
        (-319.9239, 4.049, (1.68893, 31.16)),
        (-33.0322, 16.448, None),  # 25
        (-24.1471, 1.0, (1.7725, 49.62)),
        (-213.338, 0.2, None),
        (79.7473, 3.205, (1.71736, 29.57)),
        (-323.3417, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10761304B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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

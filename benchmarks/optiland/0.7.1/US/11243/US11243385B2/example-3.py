"""US11243385B2/example-3: zoom lens, 20 elements, 103 to 420 mm, f/4.6 to 7.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d18, d25, d28, d35
    1: (103.0, 4.6, 11.86, 13.7, 26.57, 13.53, 23.32, 20.76, 19.73, 18.6),
    2: (200.0, 5.2, 6.17, 68.29, 19.68, 18.59, 18.27, 12.22, 21.94, 32.31),
    3: (420.0, 7.2, 2.95, 98.51, 2.49, 24.22, 12.63, 1.5, 27.34, 59.53),
}


def rows(d5, d10, d16, d18, d25, d28, d35):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (140.436, 6.5, (1.497, 81.54)),  # 1
        (2367.137, 0.2, None),
        (152.737, 2.7, (1.6134, 44.27)),
        (71.935, 9.4, (1.43875, 94.66)),
        (1232.271, d5, None),  # 5
        (809.007, 1.5, (1.6968, 55.53)),
        (62.205, 3.7, None),
        (-58.277, 1.5, (1.497, 81.54)),
        (78.375, 2.8, (1.76182, 26.52)),
        (685.735, d10, None),  # 10
        (49.577, 6.0, (1.497, 81.54)),
        (-72.478, 0.2, None),
        (62.006, 6.0, (1.5927, 35.31)),
        (-55.369, 1.5, (1.95375, 32.32)),
        (113.703, 5.0, None),  # 15
        (INF, d16, None),  # 16: stop
        (-35.535, 1.1, (1.43875, 94.93)),
        (-149.322, d18, None),
        (-504.865, 3.5, (1.69895, 30.13)),
        (-39.275, 0.2, None),  # 20
        (144.914, 5.2, (1.51742, 52.43)),
        (-32.976, 1.1, (2.0509, 26.94)),
        (-281.312, 0.2, None),
        (51.291, 3.5, (1.497, 81.54)),
        (-180.611, d25, None),  # 25
        (63.009, 3.2, (1.64769, 33.79)),
        (-154.556, 1.2, (1.7725, 49.6)),
        (36.508, d28, None),
        (123.984, 4.0, (1.48749, 70.23)),
        (-67.413, 2.07, None),  # 30
        (-93.888, 1.4, (1.59282, 68.63)),
        (81.759, 3.81, None),
        (-48.665, 1.4, (1.497, 81.54)),
        (45.429, 4.2, (1.72047, 34.71)),
        (309.933, d35, None),  # 35
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11243385B2/example-3")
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US11243385B2/example-1: zoom lens, 21 elements, 103 to 495 mm, f/4.6 to 7.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d18, d25, d28, d31, d36
    1: (103.0, 4.6, 11.86, 7.25, 26.0, 13.34, 16.21, 20.42, 11.67, 14.53, 19.51),
    2: (225.0, 5.2, 5.49, 68.53, 19.3, 20.69, 8.86, 11.95, 20.15, 11.01, 29.73),
    3: (495.0, 7.2, 2.5, 97.26, 2.5, 27.55, 2.0, 2.02, 30.07, 2.24, 55.31),
}


def rows(d5, d10, d16, d18, d25, d28, d31, d36):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (108.439, 7.6, (1.497, 81.54)),  # 1
        (541.742, 0.2, None),
        (124.674, 2.7, (1.83481, 42.74)),
        (66.426, 11.37, (1.497, 81.54)),
        (1553.873, d5, None),  # 5
        (502.135, 1.5, (1.72916, 54.68)),
        (56.262, 4.52, None),
        (-51.317, 1.5, (1.497, 81.54)),
        (71.789, 3.6, (1.76182, 26.52)),
        (-2285.939, d10, None),  # 10
        (50.664, 6.74, (1.43875, 94.66)),
        (-88.025, 0.2, None),
        (48.786, 6.1, (1.62004, 36.26)),
        (-95.684, 1.6, (1.95375, 32.32)),
        (75.879, 5.0, None),  # 15
        (INF, d16, None),  # 16: stop
        (-36.113, 1.2, (1.5941, 60.47)),
        (-89.48, d18, None),
        (-213.979, 4.0, (1.69895, 30.13)),
        (-39.128, 0.2, None),  # 20
        (116.172, 5.5, (1.48749, 70.23)),
        (-35.878, 1.2, (2.0509, 26.94)),
        (-131.552, 0.2, None),
        (45.954, 3.28, (1.497, 81.54)),
        (277.018, d25, None),  # 25
        (135.907, 3.21, (1.64769, 33.79)),
        (-62.136, 1.2, (1.7725, 49.6)),
        (38.802, d28, None),
        (55.78, 7.37, (1.53172, 48.84)),
        (-40.294, 1.4, (1.76182, 26.52)),  # 30
        (-55.752, d31, None),
        (-80.13, 1.5, (1.59282, 68.63)),
        (50.828, 4.46, None),
        (-62.892, 1.5, (1.497, 81.54)),
        (66.944, 4.21, (1.72047, 34.71)),  # 35
        (-350.979, d36, None),
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11243385B2/example-1")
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
    # From surface 36, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[35:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

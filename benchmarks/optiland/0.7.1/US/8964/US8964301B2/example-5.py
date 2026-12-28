"""US8964301B2/example-5: zoom lens, 16 elements, 1 to 1.29 mm, f/2 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 122.35
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d12, d16, d18, d28, d32
    1: (1.0, 2.0, 0.753, 2.976, 0.112, 0.079, -0.000924),
    2: (1.19, 2.41, 0.295, 2.384, 0.936, 0.305, -0.001631),
    3: (1.29, 2.6, 0.126, 2.051, 1.324, 0.419, -0.001844),
}


def rows(d12, d16, d18, d28, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (3.93, 0.557, (1.7725, 49.6)),  # 1: stop
        (10.295, 0.01, None),
        (3.09, 0.112, (1.7725, 49.6)),
        (1.573, 0.542, None),
        (5.077, 0.107, (1.804, 46.57)),  # 5
        (1.97, 0.512, None),
        (-4.564, 0.087, (1.8467, 23.78)),
        (4.215, 0.741, None),
        (-2.726, 0.097, (1.64, 60.08)),
        (-5.966, 0.079, None),  # 10
        (-3.921, 0.493, (1.5174, 52.43)),
        (-2.247, d12, None),
        (-979.029, 0.252, (1.738, 32.26)),
        (-5.717, 0.01, None),
        (3.855, 0.285, (1.7995, 42.22)),  # 15
        (26.468, d16, None),
        (6.194, 0.145, (1.4875, 70.23)),
        (-7.921, d18, None),
        (2.223, 0.297, (1.54, 59.46)),
        (-1.707, 0.075, (1.6398, 34.46)),  # 20
        (1.567, 0.145, None),
        (-127.302, 0.16, (1.6779, 55.34)),
        (-3.353, 0.127, None),
        (-1.299, 0.069, (1.7995, 42.22)),
        (3.932, 0.351, (1.497, 81.54)),  # 25
        (-1.89, 0.01, None),
        (7.468, 0.459, (1.5891, 61.14)),
        (-1.832, d28, None),
        (4.858, 0.3, (1.5638, 60.67)),
        (-6.724, 0.919, None),  # 30
        (INF, 1.531, (1.5168, 64.2)),
        (INF, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US8964301B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number)) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
print(json.dumps(out))

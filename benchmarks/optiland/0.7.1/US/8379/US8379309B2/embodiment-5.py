"""US8379309B2/embodiment-5: zoom lens, 18 elements, 103 to 290.903 mm, f/4.1 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d22, d33
    1: (103.0002, 4.10008, 6.0244, 1.6399, 22.0268, 13.4234, 16.6908, 19.99662),
    2: (173.1132, 5.20084, 3.5079, 52.1654, 5.8466, 12.3236, 10.2861, 21.192583),
    3: (290.9033, 5.77077, 2.0889, 63.717, 4.0101, 11.2572, 1.349, 42.759457),
}


def rows(d5, d8, d13, d22, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (105.8926, 5.0, (1.48749, 70.4)),  # 1
        (-871.7526, 0.2, None),
        (86.1805, 1.3353, (1.64769, 33.8)),
        (47.0693, 7.0, (1.497, 81.6)),
        (398.9812, d5, None),  # 5
        (43.8632, 0.8452, (1.67003, 47.2)),
        (33.2284, 3.2706, (1.5168, 64.2)),
        (70.7321, d8, None),
        (-250.0599, 0.8018, (1.7552, 27.5)),
        (16.7432, 2.8891, (1.94595, 18)),  # 10
        (97.2583, 0.5664, None),
        (-646.1468, 0.9339, (1.84666, 23.9)),
        (36.7248, d13, None),
        (INF, 16.8034, None),  # 14: stop
        (33.2862, 2.2854, (1.497, 81.6)),  # 15
        (-557.6932, 0.2, None),
        (INF, 0.8, (1.72825, 28.3)),
        (26.9212, 4.2684, None),
        (50.3533, 2.6776, (1.5168, 64.2)),
        (-47.9791, 0.2, None),  # 20
        (25.9135, 2.5716, (1.60625, 63.7)),
        (1577.4508, d22, None),
        (152.458, 0.8, (1.91082, 35.2)),
        (22.0431, 1.453, None),
        (-39.8008, 2.7309, (1.75211, 25)),  # 25
        (-11.6792, 0.8, (1.73351, 51.2)),
        (79.1885, 1.7197, None),
        (29.2333, 4.8989, (1.48749, 70.4)),
        (-17.5091, 2.8032, None),
        (-14.9296, 0.8, (1.73351, 51.2)),  # 30
        (-27.0717, 0.2, None),
        (-420.4625, 1.3366, (1.84666, 23.8)),
        (-169.6232, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8379309B2/embodiment-5")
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

"""US11906717B2/example-3: zoom lens, 23 elements, 72.801 to 192.001 mm, f/4.66 to 6.05. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d6, d12, d23, d27, d31, d35
    1: (72.8006, 4.65781, 17.0656, 5.6338, 37.7638, 7.0, 16.4128, 21.3965, 22.632905),
    2: (118.2279, 5.60005, None, 26.3132, 21.7946, 4.2009, 19.9047, 17.6841, 41.596582),
    3: (192.0006, 6.0543, None, 56.2931, 13.887, 2.0, 22.3569, 8.4071, 58.454133),
}


def rows(d6, d12, d23, d27, d31, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (301.9111, 1.5, (1.90366, 31.3)),  # 1
        (136.3349, 0.2, None),
        (148.3501, 4.6954, (1.497, 81.6)),
        (-290.7725, 0.15, None),
        (68.8921, 5.0739, (1.437, 95.1)),  # 5
        (387.8932, d6, None),
        (-116.2499, 1.1, (1.58913, 61.3)),
        (79.1638, 1.201, None),
        (INF, 1.0, (1.59349, 67)),
        (39.4488, 0.01, (1.56732, 42.8)),  # 10
        (39.4488, 2.5458, (1.84666, 23.8)),
        (84.3268, d12, None),
        (163.9236, 2.1133, (1.87071, 40.7)),
        (-77.2366, 0.2, None),
        (30.6513, 4.2527, (1.497, 81.6)),  # 15
        (-43.9599, 0.01, (1.56732, 42.8)),
        (-43.9599, 1.0, (2.001, 29.1)),
        (122.1924, 2.0, None),
        (INF, 4.4871, None),  # 19: stop
        (772.6217, 0.8, (1.85344, 26.5)),  # 20
        (42.6049, 0.01, (1.56732, 42.8)),
        (42.6049, 2.845, (1.8061, 33.3)),
        (-58.6641, d23, None),
        (5192.8451, 2.5966, (1.86966, 20)),
        (-25.8143, 0.01, (1.56732, 42.8)),  # 25
        (-25.8143, 0.6, (1.8061, 33.3)),
        (27.8801, d27, None),
        (60.9574, 6.2597, (1.65763, 55.4)),
        (-33.4766, 0.01, (1.56732, 42.8)),
        (-33.4766, 1.2, (1.881, 20.9)),  # 30
        (-51.12, d31, None),
        (-86.9612, 3.653, (1.85883, 30)),
        (-32.9299, 0.01, (1.56732, 42.8)),
        (-32.9299, 1.3, (1.8042, 46.5)),
        (99.1101, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11906717B2/example-3")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

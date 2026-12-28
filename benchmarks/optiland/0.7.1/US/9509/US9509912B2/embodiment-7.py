"""US9509912B2/embodiment-7: zoom lens, 16 elements, 56.8 to 241.19 mm, f/4.16 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d24, d28, d30
    1: (56.8, 4.16, 13.52, 7.0, 25.5, 15.17, 4.1, 11.35, 39.68),
    2: (133.0, 5.18, 5.86, 45.0, 13.04, 10.24, 2.95, 12.5, 57.07),
    3: (241.19, 5.88, 3.24, 62.0, 1.5, 14.9, 2.0, 13.45, 63.95),
}


def rows(d5, d12, d18, d24, d28, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (68.733, 5.45, (1.48749, 70.2)),  # 1
        (37291.342, 0.15, None),
        (87.968, 1.7, (1.65412, 39.7)),
        (36.968, 6.67, (1.48749, 70.2)),
        (197.368, d5, None),  # 5
        (-1985.689, 0.8, (1.7725, 49.6)),
        (18.807, 2.55, (1.80809, 22.8)),
        (39.088, 2.19, None),
        (-32.201, 0.8, (1.883, 40.8)),
        (-331.821, 1.0, None),  # 10
        (-358.698, 1.83, (1.84666, 23.8)),
        (-94.011, d12, None),
        (242.735, 2.83, (1.804, 46.6)),
        (-52.182, 1.11, None),
        (30.515, 5.41, (1.497, 81.5)),  # 15
        (-49.507, 1.12, (1.90366, 31.3)),
        (147.511, 4.79, None),
        (INF, d18, None),  # 18: stop
        (-175.459, 1.0, (1.8061, 33.3)),
        (31.9, 0.46, None),  # 20
        (37.532, 3.27, (1.72916, 54.7)),
        (-56.172, 0.1, None),
        (31.821, 2.53, (1.65844, 50.9)),
        (278.912, d24, None),
        (-161.41, 1.56, (1.76182, 26.5)),  # 25
        (-41.18, 2.19, None),
        (-39.437, 0.7, (1.6968, 55.5)),
        (27.576, d28, None),
        (41.829, 1.96, (1.54072, 47.2)),
        (83.898, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9509912B2/embodiment-7")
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

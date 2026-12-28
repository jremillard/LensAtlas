"""US10338360B2/table-25: zoom lens, 15 elements, 71.999 to 291.198 mm, f/4.1 to 6.4. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d18, d23, d26
    1: (71.999, 4.1, 11.2, 3.908, 25.643, 4.503, 20.239, 22.018, 39.002557),
    2: (147.929, 4.96, 5.4, 49.052, 16.628, 19.698, 14.059, 16.569, 44.451794),
    3: (291.198, 6.4, 2.7, 73.418, 8.09, 40.916, 1.379, 3.3, 57.719377),
}


def rows(d5, d10, d16, d18, d23, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (72.212, 5.94, (1.48749, 70.24)),  # 1
        (579.395, 0.15, None),
        (98.922, 1.7, (1.762, 40.1)),
        (45.041, 8.27, (1.497, 81.55)),
        (253.781, d5, None),  # 5
        (-186.376, 1.2, (1.8044, 39.58)),
        (23.884, 2.96, (1.84666, 23.78)),
        (167.039, 2.101, None),
        (-52.427, 1.1, (1.804, 46.58)),
        (278.728, d10, None),  # 10
        (-120.109, 3.22, (1.65844, 50.88)),
        (-37.628, 0.2, None),
        (46.936, 4.92, (1.497, 81.55)),
        (-58.295, 1.2, (1.90366, 31.31)),
        (-165.766, 2.7, None),  # 15
        (INF, d16, None),  # 16: stop
        (-37.889, 1.1, (1.8044, 39.58)),
        (-81.68, d18, None),
        (-257.534, 3.54, (1.7725, 49.62)),
        (-41.773, 0.2, None),  # 20
        (55.108, 5.272, (1.48749, 70.24)),
        (-38.704, 1.0, (1.90366, 31.31)),
        (-111.116, d23, None),
        (-467.599, 2.11, (1.84666, 23.78)),
        (-45.763, 1.0, (1.7725, 49.6)),  # 25
        (33.276, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338360B2/table-25")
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

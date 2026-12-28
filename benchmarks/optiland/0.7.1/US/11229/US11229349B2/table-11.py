"""US11229349B2/table-11: zoom lens, 9 elements, 41.197 to 77.501 mm, f/11.44 to 21.53. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1

POSITIONS = {  # focal length, F-number, half field, d4, d7, d12
    1: (41.197, 11.444, 14.837, 2.183, 25.631, 15.078),
    2: (57.04, 15.845, 10.55, 9.497, 23.217, 10.178),
    3: (77.501, 21.528, 7.716, 14.873, 24.709, 3.31),
}


def rows(d4, d7, d12):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 6.852, None),  # 1: stop
        (21.319, 0.5, (1.8467, 23.78)),
        (16.922, 2.047, (1.497, 81.61)),
        (-55.92, d4, None),
        (-22.209, 1.0, (1.8348, 42.72)),  # 5
        (13.561, 3.284, (1.7618, 26.61)),
        (2008.731, d7, None),
        (INF, 5.203, (1.623, 58.12)),
        (-30.09, 0.2, None),
        (44.482, 8.56, (1.7433, 49.22)),  # 10
        (-24.54, 1.5, (1.8467, 23.78)),
        (-101.496, d12, None),
        (-24.067, 4.045, (1.8467, 23.78)),
        (-12.98, 1.5, (1.7205, 34.71)),
        (78.037, 11.624, None),  # 15
        (INF, 4.2, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11229349B2/table-11")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

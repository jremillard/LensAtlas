"""US8582212B2/example-1-1: zoom lens, 13 elements, 40.804 to 147.015 mm, f/4.08 to 5.87. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d21, d25
    1: (40.804, 4.08, 15.205, 0.8, 19.251, 10.473, 19.38),
    2: (77.526, 4.45, None, 36.336, 5.3, 10.957, 23.228),
    3: (147.015, 5.87, None, 60.036, 1.022, 2.294, 46.555),
}


def rows(d3, d9, d21, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (87.805, 5.0, (1.51633, 64.14)),  # 1
        (-87.805, 2.1, (1.78472, 25.68)),
        (-178.563, d3, None),
        (107.059, 1.13, (1.72916, 54.68)),
        (18.723, 1.247, None),  # 5
        (19.754, 2.205, (1.84666, 23.78)),
        (40.83, 1.481, None),
        (-47.239, 1.02, (1.788, 47.37)),
        (340.768, d9, None),
        (INF, 0.9, None),  # 10: stop
        (36.669, 2.276, (1.497, 81.54)),
        (-101.134, 0.15, None),
        (26.352, 3.17, (1.48749, 70.23)),
        (-39.131, 1.2, (1.91082, 35.25)),
        (401.57, 10.124, None),  # 15
        (-40.884, 0.95, (1.834, 37.16)),
        (33.793, 1.277, None),
        (63.406, 2.973, (1.60311, 60.64)),
        (-25.058, 0.15, None),
        (35.694, 2.29, (1.7725, 49.6)),  # 20
        (-128.815, d21, None),
        (-37.415, 1.7, (1.5927, 35.31)),
        (-22.381, 4.7, None),
        (-19.39, 1.0, (1.60311, 60.64)),
        (86.781, d25, None),  # 25
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8582212B2/example-1-1")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

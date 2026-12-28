"""US11229349B2/table-16: zoom lens, 10 elements, 41.042 to 115.84 mm, f/11.4 to 32.18. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16
    1: (41.042, 11.401, 15.164, 1.96, 32.024, 33.39),
    2: (65.022, 18.062, 9.434, 16.551, 27.029, 23.795),
    3: (115.84, 32.178, 5.274, 27.994, 37.155, 2.226),
}


def rows(d5, d11, d16):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 6.852, None),  # 1: stop
        (-9.018, 0.5, (1.8503, 32.27)),
        (-10.789, 0.2, None),
        (308.653, 2.66, (1.497, 81.61)),
        (-14.998, d5, None),  # 5
        (-14.091, 0.7, (1.8348, 42.72)),
        (44.283, 1.24, None),
        (-19.461, 1.0, (1.8348, 42.72)),
        (-42.747, 0.2, None),
        (120.455, 4.022, (1.6477, 33.84)),  # 10
        (-15.011, d11, None),
        (164.593, 6.656, (1.6385, 55.45)),
        (-43.55, 0.2, None),
        (47.16, 9.112, (1.497, 81.61)),
        (-38.35, 1.5, (1.8467, 23.78)),  # 15
        (-124.286, d16, None),
        (-74.575, 4.318, (1.8467, 23.78)),
        (-18.298, 1.5, (1.8503, 32.27)),
        (63.815, 11.766, None),
        (INF, 4.2, (1.5168, 64.2)),  # 20
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11229349B2/table-16")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US12189098B2/example-6: zoom lens, 12 elements, 50.36 to 150 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d21, d23
    1: (50.36, 4.12, 12.1, 1.25, 34.16, 14.0, 14.65),
    2: (94.13, 4.12, 6.41, 20.25, 15.16, 5.92, 22.73),
    3: (150.0, 4.12, 4.01, 32.91, 2.5, 13.69, 14.96),
}


def rows(d6, d11, d21, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (183.897, 2.86, (1.497, 81.5)),  # 1
        (-164.756, 0.2, None),
        (44.535, 4.37, (1.497, 81.5)),
        (327.457, 13.5, None),
        (1448.057, 1.2, (1.85478, 24.8)),  # 5
        (95.116, d6, None),
        (109.04, 1.0, (1.497, 81.5)),
        (26.58, 2.12, None),
        (-35.01, 0.8, (1.83481, 42.7)),
        (51.613, 1.24, (1.95906, 17.5)),  # 10
        (4281.22, d11, None),
        (INF, 1.99, None),  # 12: stop
        (29.085, 3.58, (1.497, 81.5)),
        (-32.787, 0.19, None),
        (24.189, 4.34, (1.48749, 70.2)),  # 15
        (-21.298, 0.8, (1.90366, 31.3)),
        (113.532, 10.91, None),
        (51.154, 2.43, (1.72825, 28.5)),
        (-29.228, 5.52, None),
        (-18.46, 0.8, (1.7725, 49.6)),  # 20
        (20.506, d21, None),
        (28.397, 3.91, (1.497, 81.5)),
        (-89.54, d23, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12189098B2/example-6")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

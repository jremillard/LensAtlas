"""US11229349B2/table-6: zoom lens, 10 elements, 41.158 to 77.548 mm, f/13.72 to 25.85. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d14
    1: (41.158, 13.72, 15.013, 1.922, 24.236, 17.4),
    2: (56.997, 18.999, 10.59, 9.924, 22.607, 11.027),
    3: (77.548, 25.849, 7.712, 15.232, 25.282, 3.044),
}


def rows(d4, d9, d14):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 6.852, None),  # 1: stop
        (23.278, 0.8, (1.8467, 23.78)),
        (19.0, 1.949, (1.497, 81.61)),
        (-49.084, d4, None),
        (-112.313, 1.0, (1.8348, 42.72)),  # 5
        (46.171, 1.906, None),
        (-10.095, 1.5, (1.8061, 33.27)),
        (48.626, 4.298, (1.7408, 27.76)),
        (-13.729, d9, None),
        (99.898, 5.752, (1.497, 81.61)),  # 10
        (-32.513, 0.2, None),
        (34.34, 7.321, (1.497, 81.61)),
        (-34.801, 1.5, (1.8467, 23.78)),
        (-85.464, d14, None),
        (-27.869, 3.373, (1.8467, 23.78)),  # 15
        (-15.115, 1.5, (1.7234, 37.99)),
        (102.739, 11.47, None),
        (INF, 4.2, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11229349B2/table-6")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US9678412B2/example-1: zoom lens, 17 elements, 23.77 to 17.2 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10260.0
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d9, d13, d17, d24, d34
    1: (23.77, 2.5, 25.52, 37.93, 7.01, 16.26, 24.48, 13.18),
    2: (20.22, 2.5, 29.31, 35.17, 16.68, 9.36, 31.25, 6.41),
    3: (17.2, 2.5, 33.41, 26.84, 31.62, 2.74, 37.27, 0.4),
}


def rows(d9, d13, d17, d24, d34):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.0, None),  # 1
        (84.54, 3.66, (1.67, 47.2)),
        (37.43, 14.91, None),
        (253.14, 2.97, (1.5638, 60.83)),
        (52.45, 14.62, None),  # 5
        (-3691.81, 8.32, (1.5317, 48.84)),
        (-63.87, 0.2, None),
        (3809.96, 2.9, (1.7408, 27.76)),
        (86.61, d9, None),
        (-287.9, 7.34, (1.5168, 64.2)),  # 10
        (-43.53, 0.51, None),
        (-55.68, 2.48, (1.4875, 70.44)),
        (70.97, d13, None),
        (2270.2, 6.74, (1.5638, 60.83)),
        (-63.42, 21.08, None),  # 15
        (42.76, 5.69, (1.5168, 64.2)),
        (-1143.25, d17, None),
        (-129.81, 1.36, (1.497, 81.61)),
        (28.96, 7.21, None),
        (-56.23, 1.25, (1.497, 81.61)),  # 20
        (-460.62, 2.42, None),
        (53.86, 4.63, (1.6889, 31.16)),
        (-1483.86, 9.67, None),
        (INF, d24, None),  # 24: stop
        (-293.59, 6.49, (1.497, 81.61)),  # 25
        (-29.94, 2.75, None),
        (-26.99, 1.86, (1.7859, 43.93)),
        (229.63, 0.2, None),
        (70.04, 8.75, (1.497, 81.61)),
        (-44.59, 0.2, None),  # 30
        (98.69, 1.95, (1.834, 37.35)),
        (41.85, 2.78, None),
        (52.77, 9.13, (1.497, 81.61)),
        (-72.71, d34, None),
        (84.05, 5.07, (1.497, 81.61)),  # 35
        (-171.01, 10.5, None),
        (INF, 70.0, (1.5168, 64.2)),
        (INF, 5.0, None),
        (INF, 3.0, (1.4875, 70.44)),
        (INF, 0.5, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US9678412B2/example-1")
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
    lens = build(table, focal / f_number, angle, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 36, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number, 0.0)) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[35:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))

"""US9678412B2/example-5: zoom lens, 17 elements, 23.76 to 17.19 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10240.0
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d9, d13, d17, d24, d34
    1: (23.76, 2.5, 25.54, 21.91, 8.07, 15.7, 16.75, 15.16),
    2: (20.21, 2.5, 29.33, 19.64, 16.79, 8.19, 24.47, 8.49),
    3: (17.19, 2.5, 33.45, 17.16, 27.27, 2.17, 30.59, 0.4),
}


def rows(d9, d13, d17, d24, d34):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.0, None),  # 1
        (83.8, 3.65, (1.6584, 50.85)),
        (37.4, 14.19, None),
        (182.56, 2.97, (1.744, 44.9)),
        (49.19, 24.26, None),  # 5
        (237.44, 10.0, (1.5955, 39.22)),
        (-64.86, 6.57, None),
        (-2981.07, 2.49, (1.8052, 25.46)),
        (63.8, d9, None),
        (-905.08, 8.34, (1.5168, 64.2)),  # 10
        (-40.96, 0.51, None),
        (-51.16, 2.23, (1.497, 81.61)),
        (73.9, d13, None),
        (156.01, 6.74, (1.5168, 64.2)),
        (-79.08, 14.14, None),  # 15
        (45.22, 5.56, (1.6385, 55.45)),
        (365.67, d17, None),
        (645.48, 1.55, (1.4875, 70.44)),
        (27.15, 9.09, None),
        (-64.94, 1.64, (1.4875, 70.44)),  # 20
        (934.06, 4.64, None),
        (53.01, 3.31, (1.7618, 26.61)),
        (227.23, 17.16, None),
        (INF, d24, None),  # 24: stop
        (-151.14, 6.86, (1.497, 81.61)),  # 25
        (-30.07, 2.57, None),
        (-27.25, 1.61, (1.8061, 40.73)),
        (196.43, 1.15, None),
        (73.67, 7.9, (1.4875, 70.44)),
        (-41.87, 5.02, None),  # 30
        (102.13, 1.91, (1.834, 37.35)),
        (42.71, 2.61, None),
        (52.45, 9.04, (1.497, 81.61)),
        (-73.01, d34, None),
        (70.02, 5.62, (1.497, 81.61)),  # 35
        (-173.34, 10.51, None),
        (INF, 70.0, (1.5168, 64.2)),
        (INF, 5.0, None),
        (INF, 3.0, (1.4875, 70.44)),
        (INF, 0.5, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US9678412B2/example-5")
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

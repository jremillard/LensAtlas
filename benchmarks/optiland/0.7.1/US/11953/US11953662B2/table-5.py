"""US11953662B2/table-5: zoom lens, 20 elements, 72.08 to 155.38 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, object distance, d5, d15, d26, d30, d35, d37
    1: (72.08, 4.6, 17.4, INF, 4.727, 25.708, 3.798, 24.55, 38.879, 0.999352),
    2: (135.0, 5.2, 9.2, INF, 39.306, 14.038, 6.44, 21.908, 50.549, 0.995806),
    3: (291.36, 5.8, 4.2, INF, 72.871, 2.069, 6.039, 22.308, 62.518, 1.00558),
    4: (67.02, 4.6, 17.5, 709.0, 4.727, 25.708, 5.058, 23.29, 38.879, 0.999377),
    5: (109.91, 5.1, 9.2, 674.8, 39.306, 14.038, 9.978, 18.37, 50.549, 0.996477),
    6: (155.38, 5.7, 4.5, 641.1, 72.871, 2.069, 18.5, 9.848, 62.518, 1.008969),
}


def rows(d5, d15, d26, d30, d35, d37):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (95.196, 5.4, (1.48749, 70.2)),  # 1
        (1048.248, 0.2, None),
        (98.354, 1.95, (1.834, 37.2)),
        (55.577, 7.7, (1.497, 81.6)),
        (535.33, d5, None),  # 5
        (-132.192, 0.96, (1.6779, 55.3)),
        (26.384, 2.55, (1.85025, 30)),
        (51.942, 3.2, None),
        (-628.205, 2.7, (1.883, 40.8)),
        (-56.093, 0.2, None),  # 10
        (337.136, 1.2, (1.83481, 42.7)),
        (23.007, 4.09, (1.74077, 27.8)),
        (73.05, 3.49, None),
        (-28.923, 1.2, (1.83481, 42.7)),
        (-98.641, d15, None),  # 15
        (INF, 1.8, None),  # 16: stop
        (392.109, 3.0, (1.804, 46.5)),
        (-67.683, 0.2, None),
        (43.172, 6.2, (1.497, 81.6)),
        (-39.747, 1.2, (2.001, 29.1)),  # 20
        (-182.641, 19.472, None),
        (87.196, 1.2, (2.001, 29.1)),
        (36.585, 5.7, (1.497, 81.6)),
        (-77.089, 0.2, None),
        (62.514, 3.2, (1.91082, 35.2)),  # 25
        (-362.076, d26, None),
        (-2384.919, 2.13, (1.84666, 23.8)),
        (-59.225, 1.98, None),
        (-56.838, 0.8, (1.7725, 49.6)),
        (35.387, d30, None),  # 30
        (-26.929, 1.3, (1.497, 81.6)),
        (-51.275, 0.2, None),
        (50.776, 5.9, (1.57501, 41.5)),
        (-58.271, 1.2, (1.90366, 31.3)),
        (-3275.839, d35, None),  # 35
        (INF, 1.5, (1.51633, 64.1)),
        (INF, d37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11953662B2/table-5")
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number, 0.0)) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))

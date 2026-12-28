"""US10432870B2/table-1: zoom lens, 22 elements, 153.714 to 487.441 mm, f/5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d5, d10, d17, d20
    1: (153.714, 5.768, 7.985, 67.301, 59.143, 5.714, 17.273),
    2: (272.696, 5.768, 4.491, 98.446, 29.356, 9.807, 11.822),
    3: (487.441, 5.768, 2.497, 122.526, 1.0, 8.569, 17.335),
}


def rows(d5, d10, d17, d20):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (280.4148, 3.0, (1.80611, 40.73)),  # 1
        (110.7885, 10.537, (1.497, 81.61)),
        (-2999.6108, 0.3, None),
        (114.076, 10.155, (1.497, 81.61)),
        (-4460.5316, d5, None),  # 5
        (-6674.7083, 2.0, (1.72916, 54.67)),
        (54.7001, 4.876, None),
        (-57.6848, 2.0, (1.6968, 55.46)),
        (77.4198, 4.239, (1.84666, 23.78)),
        (-329.5759, d10, None),  # 10
        (149.1621, 4.649, (1.59282, 68.62)),
        (-89.817, 0.3, None),
        (81.9796, 4.437, (1.497, 81.61)),
        (-190.0065, 0.3, None),
        (51.9277, 5.973, (1.497, 81.61)),  # 15
        (-70.0945, 1.8, (1.84666, 23.78)),
        (-504.5313, d17, None),
        (-157.8135, 3.265, (1.84666, 23.78)),
        (-44.6655, 1.0, (1.744, 44.72)),
        (72.4416, d20, None),  # 20
        (INF, 10.907, None),  # 21: stop
        (679.7501, 1.0, (1.92286, 20.88)),
        (28.2194, 4.389, (1.64769, 33.84)),
        (-34.3733, 1.0, None),
        (480.8903, 3.839, (1.72047, 34.71)),  # 25
        (-21.7777, 1.0, (1.72916, 54.67)),
        (31.4475, 3.145, None),
        (975.0376, 4.679, (1.60342, 38.01)),
        (-17.9113, 1.0, (1.83481, 42.72)),
        (111.6078, 0.3, None),  # 30
        (37.1016, 4.389, (1.62004, 36.3)),
        (-74.8487, 16.468, None),
        (31.2209, 5.547, (1.62004, 36.3)),
        (-123.0101, 1.5, (1.95375, 32.32)),
        (81.3637, 6.939, None),  # 35
        (-28.4722, 1.5, (1.95375, 32.32)),
        (-56.4443, 31.487, None),
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10432870B2/table-1")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

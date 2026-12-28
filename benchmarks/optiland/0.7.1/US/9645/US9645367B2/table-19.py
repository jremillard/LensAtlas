"""US9645367B2/table-19: zoom lens, 18 elements, 123.5 to 437 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d6, d11, d18, d27, d34
    1: (123.5, 4.6, 9.7, 5.0, 45.297, 33.932, 27.656, 41.501336),
    2: (232.0, 5.3, 5.2, 70.129, 20.245, 24.195, 18.747, 60.149985),
    3: (437.0, 5.8, 2.8, 127.521, 3.0, 9.47, 1.6, 92.020591),
}


def rows(d6, d11, d18, d27, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (456.569, 2.9, (1.79952, 42.2)),  # 1
        (142.163, 0.3, None),
        (149.277, 9.323, (1.497, 81.6)),
        (-633.8, 0.1, None),
        (140.083, 8.804, (1.497, 81.6)),  # 5
        (-2038.146, d6, None),
        (138.728, 2.024, (1.7495, 35.3)),
        (76.688, 11.632, None),
        (720.104, 1.5, (1.618, 63.4)),
        (47.161, 3.592, (1.76182, 26.5)),  # 10
        (91.497, d11, None),
        (80.521, 4.571, (1.497, 81.6)),
        (-176.382, 3.952, None),
        (-61.974, 1.5, (1.7725, 49.6)),
        (-599.452, 0.1, None),  # 15
        (74.144, 3.355, (1.7495, 35.3)),
        (150.056, 3.5, None),
        (INF, d18, None),  # 18: stop
        (2625.497, 1.5, (1.78472, 25.7)),
        (117.351, 1.309, None),  # 20
        (-4704.844, 4.666, (1.48749, 70.2)),
        (-54.858, 0.1, None),
        (152.559, 6.683, (1.62299, 58.2)),
        (-41.191, 1.4, (1.79952, 42.2)),
        (-248.043, 0.1, None),  # 25
        (68.815, 4.389, (1.58913, 61.2)),
        (-633.278, d27, None),
        (200.837, 1.5, (1.83481, 42.7)),
        (48.72, 2.698, None),
        (-313.694, 5.228, (1.69895, 30.1)),  # 30
        (-35.565, 1.5, (1.497, 81.6)),
        (-136.39, 16.57, None),
        (-45.567, 1.5, (1.816, 46.6)),
        (-167.314, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9645367B2/table-19")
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

"""US9645367B2/table-16: zoom lens, 17 elements, 153.7 to 439 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d8, d15, d24, d31
    1: (153.7, 4.6, 7.8, 20.778, 49.195, 19.598, 25.807, 50.204252),
    2: (260.0, 5.2, 4.7, 75.934, 29.403, 14.052, 16.275, 65.283702),
    3: (439.0, 5.8, 2.8, 119.217, 16.66, 5.0, 1.6, 89.018702),
}


def rows(d5, d8, d15, d24, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (255.245, 2.95, (1.8061, 40.9)),  # 1
        (113.275, 9.793, (1.497, 81.6)),
        (2531.658, 0.1, None),
        (136.873, 9.333, (1.497, 81.6)),
        (-1498.31, d5, None),  # 5
        (77.961, 5.016, (1.72825, 28.5)),
        (5708.122, 1.7, (1.7432, 49.3)),
        (50.273, d8, None),
        (50.203, 3.532, (1.497, 81.6)),
        (118.444, 6.578, None),  # 10
        (-77.768, 1.45, (1.7725, 49.6)),
        (99.137, 2.0, None),
        (60.096, 4.204, (1.72047, 34.7)),
        (92.196, 4.7, None),
        (INF, d15, None),  # 15: stop
        (394.826, 1.741, (1.8, 29.9)),
        (73.088, 0.7, None),
        (101.742, 6.61, (1.48749, 70.2)),
        (-62.769, 0.3, None),
        (152.246, 7.212, (1.62299, 58.2)),  # 20
        (-41.067, 1.4, (1.79952, 42.2)),
        (-196.568, 6.292, None),
        (87.318, 5.604, (1.58913, 61.2)),
        (-101.994, d24, None),
        (453.753, 1.5, (1.83481, 42.7)),  # 25
        (56.304, 2.524, None),
        (-490.756, 5.766, (1.71736, 29.5)),
        (-37.096, 2.14, (1.497, 81.6)),
        (-102.188, 15.525, None),
        (-45.286, 1.4, (1.804, 46.6)),  # 30
        (-309.91, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9645367B2/table-16")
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

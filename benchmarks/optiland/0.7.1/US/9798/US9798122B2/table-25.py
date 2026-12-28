"""US9798122B2/table-25: zoom lens, 20 elements, 72.1 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d7, d10, d15, d20, d36
    1: (72.1, 2.9, 16.8, 2.2, 15.12, 18.62, 29.1, 45.529424),
    2: (117.92, 2.9, 10.2, 27.42, 8.39, 12.63, 16.6, 45.542413),
    3: (194.0, 2.9, 6.2, 44.69, 6.19, 1.5, 12.65, 45.529022),
}


def rows(d7, d10, d15, d20, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (133.848, 2.0, (1.90366, 31.3)),  # 1
        (79.909, 9.41, (1.4586, 90.2)),
        (3114.867, 0.2, None),
        (109.975, 4.43, (1.435, 95)),
        (191.579, 0.2, None),  # 5
        (92.154, 8.2, (1.497, 81.6)),
        (-1154.616, d7, None),
        (-829.746, 4.37, (1.90366, 31.3)),
        (-68.784, 1.5, (1.6968, 55.5)),
        (44.32, d10, None),  # 10
        (-182.0, 1.3, (1.618, 63.4)),
        (41.115, 5.5, (1.80518, 25.5)),
        (589.24, 3.55, None),
        (-46.524, 1.3, (1.83481, 42.7)),
        (3900.032, d15, None),  # 15
        (-196.945, 3.8, (1.7725, 49.6)),
        (-72.511, 0.2, None),
        (88.995, 8.01, (1.497, 81.6)),
        (-41.287, 1.3, (1.7495, 35)),
        (-107.447, d20, None),  # 20
        (INF, 2.0, None),  # 21: stop
        (37.347, 8.23, (1.72916, 54.7)),
        (-234.037, 0.2, None),
        (35.757, 4.82, (1.497, 81.6)),
        (150.186, 1.57, None),  # 25
        (-192.33, 1.5, (1.83481, 42.7)),
        (21.453, 8.35, (1.497, 81.6)),
        (52.8, 2.35, None),
        (192.6, 1.1, (1.62374, 47)),
        (34.702, 2.54, None),  # 30
        (93.311, 6.0, (1.59349, 67)),
        (-88.797, 18.51, None),
        (-34.234, 1.3, (1.90366, 31.3)),
        (-68.531, 0.2, None),
        (240.131, 4.05, (1.84666, 23.8)),  # 35
        (-84.437, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798122B2/table-25")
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

"""US9784950B2/table-10: zoom lens, 14 elements, 15.45 to 43.65 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d27
    1: (15.45, 2.9, 17.7, 2.5, 8.22, 7.69, 2.752961),
    2: (26.0, 2.9, 10.4, 10.57, 5.81, 2.03, 2.754657),
    3: (43.65, 2.9, 6.1, 15.57, 1.6, 1.25, 2.751736),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (35.763, 1.2, (1.8081, 22.8)),  # 1
        (25.198, 4.2, (1.497, 81.6)),
        (353.696, 4.01, None),
        (24.078, 3.3, (1.48749, 70.2)),
        (228.251, d5, None),  # 5
        (-135.163, 0.9, (1.72916, 54.7)),
        (17.044, 1.05, None),
        (-22.735, 1.0, (1.72916, 54.7)),
        (12.022, 0.99, None),
        (12.871, 2.2, (1.84666, 23.8)),  # 10
        (72.878, 0.9, (1.72916, 54.7)),
        (22.207, d12, None),
        (INF, 1.0, None),  # 13: stop
        (44.133, 2.5, (1.60311, 60.7)),
        (-9.565, 0.9, (1.85026, 32.3)),  # 15
        (-18.402, d16, None),
        (9.641, 2.1, (1.618, 63.4)),
        (-131.855, 0.1, None),
        (16.114, 3.11, (1.43875, 95)),
        (-16.498, 1.0, (1.816, 46.6)),  # 20
        (10.994, 3.41, None),
        (17.765, 3.5, (1.6968, 55.5)),
        (-21.194, 0.99, None),
        (-8.164, 0.95, (1.834, 37.2)),
        (-16.837, 7.57, None),  # 25
        (INF, 1.2, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9784950B2/table-10")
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

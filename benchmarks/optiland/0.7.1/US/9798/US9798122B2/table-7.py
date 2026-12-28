"""US9798122B2/table-7: zoom lens, 19 elements, 72.1 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d7, d15, d20, d22, d35
    1: (72.1, 2.9, 17.2, 2.18, 27.91, 5.74, 32.53, 46.492085),
    2: (100.0, 2.9, 12.2, 20.14, 21.91, 9.07, 17.25, 46.484535),
    3: (194.0, 2.9, 6.2, 43.92, 2.1, 19.34, 3.0, 46.494628),
}


def rows(d7, d15, d20, d22, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (771.165, 2.85, (1.75249, 34.6)),  # 1
        (90.132, 8.76, (1.497, 81.6)),
        (372.727, 8.01, None),
        (145.705, 8.8, (1.497, 81.6)),
        (-331.43, 0.2, None),  # 5
        (87.823, 8.88, (1.59522, 67.7)),
        (969.953, d7, None),
        (-1778.851, 6.36, (1.85912, 34.3)),
        (-50.872, 1.3, (1.7729, 45.4)),
        (65.908, 3.75, None),  # 10
        (-256.417, 1.3, (1.618, 62.2)),
        (43.956, 6.35, (1.80518, 25.4)),
        (5674.976, 3.12, None),
        (-63.97, 1.3, (1.81184, 45.5)),
        (157.551, d15, None),  # 15
        (219.107, 5.45, (1.804, 46.6)),
        (-79.715, 0.36, None),
        (-341.413, 5.67, (1.497, 81.6)),
        (-52.088, 1.3, (1.84666, 23.8)),
        (-88.436, d20, None),  # 20
        (-70.019, 1.4, (1.71907, 41.4)),
        (-138.183, d22, None),
        (INF, 0.0, None),  # 23: stop
        (39.669, 7.38, (1.603, 65.5)),
        (-360.93, 0.1, None),  # 25
        (42.61, 5.28, (1.497, 81.6)),
        (106.076, 1.73, None),
        (-370.391, 1.4, (1.69809, 40.1)),
        (40.54, 27.23, None),
        (92.085, 4.52, (1.59522, 67.7)),  # 30
        (-92.085, 6.85, None),
        (-33.284, 1.2, (1.804, 46.6)),
        (-99.401, 0.2, None),
        (199.401, 3.41, (1.80518, 25.4)),
        (-5381.65, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798122B2/table-7")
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

"""US10310241B2/table-9: zoom lens, 14 elements, 56.497 to 290.4 mm, f/4.6 to 6.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d11, d23, d27
    1: (56.497, 4.6, 14.6, 2.4, 45.623, 5.252, 49.000752),
    2: (105.725, 4.96, 7.6, 46.685, 23.956, 9.966, 49.723822),
    3: (290.4, 6.52, 2.8, 93.054, 3.0, 3.3, 81.623355),
}


def rows(d6, d11, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (72.233, 5.94, (1.56384, 60.67)),  # 1
        (2154.156, 0.15, None),
        (198.53, 1.695, (1.65412, 39.68)),
        (53.924, 1.018, None),
        (64.003, 6.793, (1.48749, 70.24)),  # 5
        (351.929, d6, None),
        (-122.68, 1.2, (1.72, 41.98)),
        (23.598, 3.29, (1.84666, 23.78)),
        (145.444, 2.0, None),
        (-85.911, 1.1, (1.834, 37.16)),  # 10
        (104.904, d11, None),
        (85.156, 3.22, (1.60311, 60.64)),
        (-100.708, 0.2, None),
        (31.321, 4.92, (1.43875, 94.94)),
        (-69.807, 1.2, (1.8061, 33.27)),  # 15
        (264.365, 2.7, None),
        (INF, 15.347, None),  # 17: stop
        (63.407, 1.1, (1.8061, 33.27)),
        (28.316, 1.524, None),
        (196.667, 4.54, (1.58913, 61.13)),  # 20
        (-70.259, 0.2, None),
        (27.416, 3.73, (1.58313, 59.37)),
        (149.019, d23, None),
        (-1112.327, 2.11, (1.78472, 25.68)),
        (-59.735, 1.97, None),  # 25
        (-53.548, 1.0, (1.6968, 55.53)),
        (38.046, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310241B2/table-9")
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

"""US10725272B2/example-3: zoom lens, 14 elements, 71.4 to 294 mm, f/4.68 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d24
    1: (71.4, 4.68, 11.4, 3.0, 30.861, 9.676, 38.515758),
    2: (105.0, 4.76, 7.64, 27.909, 25.246, 12.274, 39.115874),
    3: (294.0, 6.45, 2.72, 54.414, 2.0, 16.047, 64.511185),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (85.0462, 5.776, (1.5168, 63.88)),  # 1
        (-660.6172, 0.468, None),
        (127.3802, 1.5, (1.62004, 36.4)),
        (39.1726, 7.903, (1.5168, 63.88)),
        (338.5447, d5, None),  # 5
        (-132.1891, 1.0, (1.6968, 55.52)),
        (19.2602, 4.667, (1.80518, 25.45)),
        (76.0183, 2.071, None),
        (-54.4201, 1.0, (1.801, 34.92)),
        (119.203, d10, None),  # 10
        (101.6158, 3.707, (1.5168, 63.88)),
        (-48.1136, d12, None),
        (32.8274, 5.339, (1.48749, 70.31)),
        (-36.1413, 1.0, (1.80518, 25.45)),
        (-208.8127, 1.719, None),  # 15
        (INF, 20.897, None),  # 16: stop
        (-111.8106, 3.901, (1.66755, 41.87)),
        (-18.5066, 1.0, (1.58913, 61.22)),
        (35.2076, 2.0, None),
        (26.2172, 5.0, (1.48749, 70.31)),  # 20
        (-44.8232, 10.387, None),
        (-18.559, 1.0, (1.7725, 49.62)),
        (39.9065, 4.006, (1.60342, 38.03)),
        (-29.6411, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10725272B2/example-3")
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

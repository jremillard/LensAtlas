"""US10254519B2/example-2: zoom lens, 17 elements, 123.22 to 185.31 mm, f/3.88 to 5.84. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d23, d28, d32
    1: (123.22, 3.88, 10.1, 31.434, 18.957, 38.727239),
    2: (185.31, 5.84, None, 2.924, 2.461, 83.73101),
}


def rows(d23, d28, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 4.255, (1.7725, 49.62)),  # 1
        (-149.7393, 0.2, None),
        (115.796, 10.155, (1.603, 65.44)),
        (-58.7006, 1.0, (1.84666, 23.78)),
        (433.9357, 0.2, None),  # 5
        (62.0332, 6.238, (1.7725, 49.62)),
        (738.5282, 3.807, None),
        (-100.5363, 1.0, (1.603, 65.44)),
        (52.2943, 2.602, None),
        (551.0548, 4.504, (1.84666, 23.78)),  # 10
        (-58.858, 0.2, None),
        (-82.6298, 1.0, (1.71999, 50.27)),
        (72.9681, 24.576, None),
        (95.9148, 4.281, (1.58913, 61.22)),
        (-102.6625, 0.2, None),  # 15
        (75.7503, 4.344, (1.60311, 60.69)),
        (-114.4692, 2.0, None),
        (-672.3722, 1.0, (1.804, 46.6)),
        (24.7527, 3.928, (1.7552, 27.57)),
        (66.7085, 2.861, None),  # 20
        (INF, 2.0, None),  # 21: stop
        (-85.9304, 1.0, (1.8061, 40.97)),
        (95.3522, d23, None),
        (95.3673, 5.651, (1.6968, 55.52)),
        (-118.9467, 0.2, None),  # 25
        (66.6897, 8.716, (1.603, 65.44)),
        (-54.4336, 1.0, (1.84666, 23.78)),
        (-696.6117, d28, None),
        (120.5984, 4.728, (1.84666, 23.78)),
        (-117.3765, 1.901, None),  # 30
        (-101.1736, 1.0, (1.801, 34.92)),
        (43.5585, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10254519B2/example-2")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

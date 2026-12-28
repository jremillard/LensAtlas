"""US11175484B2/example-4: zoom lens, 17 elements, 72.1 to 194 mm, f/4.14 to 4.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d26, d30
    1: (72.1, 4.14, 16.65, 2.0, 52.654, 3.0, 77.519239),
    2: (99.7, 4.17, 11.92, 20.205, 34.449, 5.81, 74.708391),
    3: (194.0, 4.17, 6.1, 52.654, 2.0, 5.41, 75.110165),
}


def rows(d5, d12, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (122.9116, 5.364, (1.48749, 70.31)),  # 1
        (642.7135, 0.2, None),
        (93.736, 1.7, (1.8061, 33.34)),
        (60.6328, 10.593, (1.497, 81.73)),
        (4543.6426, d5, None),  # 5
        (289.414, 1.0, (1.7725, 49.62)),
        (37.2424, 9.821, None),
        (38.9626, 3.72, (1.84666, 23.8)),
        (91.2165, 1.0, (1.804, 46.6)),
        (52.4749, 3.56, None),  # 10
        (-100.3987, 1.0, (1.60311, 60.69)),
        (253.6299, d12, None),
        (44.5612, 5.223, (1.66446, 35.87)),
        (-90.1338, 0.2, None),
        (59.0915, 5.257, (1.497, 81.73)),  # 15
        (-42.3802, 1.0, (1.902, 25.26)),
        (593.6378, 1.136, None),
        (INF, 6.982, None),  # 18: stop
        (-54.8344, 3.877, (1.80518, 25.45)),
        (-21.3112, 1.42, (1.66755, 41.87)),  # 20
        (63.0651, 4.382, None),
        (-154.1165, 1.0, (1.90366, 31.27)),
        (34.7644, 5.687, (1.603, 65.44)),
        (-40.7282, 0.2, None),
        (46.6093, 4.036, (1.804, 46.6)),  # 25
        (-182.7333, d26, None),
        (191.1371, 2.7, (1.84666, 23.8)),
        (-192.1184, 1.091, None),
        (-151.1748, 1.0, (1.61772, 49.81)),
        (34.1179, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11175484B2/example-4")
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

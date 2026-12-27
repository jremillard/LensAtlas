"""US8405906B2/table-6: camera lens, 19 elements, 71.4 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 71.4 / 2.91
HALF_FIELD = 17.065

ROWS = [  # radius, thickness, (index, Abbe number)
    (227.5832, 2.0, (1.85026, 32.35)),  # 1
    (84.5495, 10.0, (1.49782, 82.52)),
    (3639.4392, 0.1, None),
    (103.9494, 8.0, (1.49782, 82.52)),
    (-7215.7012, 0.1, None),  # 5
    (81.2067, 8.0, (1.603001, 65.46)),
    (754.5704, 2.0, None),
    (263.9907, 2.2, (1.834807, 42.72)),
    (33.5991, 7.937, None),
    (-75.6559, 2.0, (1.48749, 70.41)),  # 10
    (40.2193, 6.0, (1.84666, 23.78)),
    (441.9323, 4.468, None),
    (-46.1911, 2.2, (1.618, 63.37)),
    (-442.6275, 27.831, None),
    (-1661.3596, 4.5, (1.834807, 42.72)),  # 15
    (-91.5486, 0.1, None),
    (128.628, 7.5, (1.49782, 82.52)),
    (-60.0631, 2.0, (1.85026, 32.35)),
    (-163.2706, 21.949, None),
    (INF, 1.0, None),  # 20: stop
    (45.0978, 2.0, (1.84666, 23.78)),
    (29.5011, 10.0, (1.61772, 49.78)),
    (1494.5462, 25.0, None),
    (-174.6589, 5.0, (1.84666, 23.78)),
    (-29.3273, 2.0, (1.7495, 35.04)),  # 25
    (50.5294, 5.0, None),
    (104.6269, 2.0, (1.816, 46.62)),
    (37.1401, 8.0, (1.49782, 82.52)),
    (-84.556, 3.777, None),
    (40.8781, 8.0, (1.48749, 70.41)),  # 30
    (-282.5154, 10.0, None),
    (-55.4388, 2.0, (1.816, 46.62)),
    (-112.8659, 48.51741, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405906B2/table-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
